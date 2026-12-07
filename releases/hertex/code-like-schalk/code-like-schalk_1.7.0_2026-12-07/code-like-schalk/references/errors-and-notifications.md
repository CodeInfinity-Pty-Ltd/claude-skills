# Errors & Notifications

How uncaught exceptions are turned into a consistent envelope and surfaced as (rate-limited) notifications. Read this when adding the error service to a project, or when wiring error/notification handling. Code is distilled to show the shape.

## The error service (Flask)

Routes and controllers delegate their outer `except` here; it returns the `(envelope, status)` the framework expects **and** fires a notification through a shared `process_error`.

```python
# ===== EXCEPTION HANDLING =====

def handle_route_exception(e):
    process_error("Error in route level", str(e), "route-error", {   # real str(e) -> log + notification
        "base_url": request.base_url, "endpoint": request.endpoint,
        "method": request.method, "referer": request.referrer,
    })
    return {"success": False, "code": 500,
            "msg": "There was an internal server error in route level", "error": "Internal Error"}, 500

def handle_controller_exception(e, additional_info: dict = None):
    process_error("Error in controller level", str(e), "controller-error", {
        "function_name": sys._getframe(1).f_code.co_name,   # the controller fn that failed
        "endpoint": request.endpoint, "method": request.method,
        "referer": request.referrer, "additional_info": additional_info,
    })
    return {"success": False, "code": 500,
            "msg": "There was an internal server error in controller level", "error": "Internal Error"}, 500
```

- Both return the `(envelope, 500)` tuple — the same shape a controller returns for a success — so nothing ever escapes to the framework as a raw exception. The outgoing `error` is **masked** to `"Internal Error"`; the real `str(e)` is passed to `process_error` for the log and the notification.
- The controller handler records which function failed via `sys._getframe(1).f_code.co_name`.
- Usage is exactly the pattern in the layering: `except Exception as e: return error_service.handle_route_exception(e)` (routes) / `handle_controller_exception(e)` (controllers).

## `process_error`

```python
def process_error(msg, error, sub_topic, additional_info, limited: bool = True):
    logger.error({"msg": msg, "error": error, "sub_topic": sub_topic, "additional_info": additional_info})
    # stringify datetimes in additional_info (one level deep) so the payload is JSON-safe
    ...
    if limited and notification_service.limit_has_been_reached("error", sub_topic):
        return {"success": True, "code": 200, "msg": "notification limit reached"}
    try:
        producer.start_to_produce({"notification_data": {"topic": "error", "data": data}}, "notification")
    except Exception as e:
        logger.error({"msg": "error producing notification", "error": str(e)})
        return {"success": False, "code": 500, "msg": "error producing notification", "error": str(e)}
    return {"success": True, "code": 200, "msg": "notification produced"}
```

- Logs first, then emits. Returns the envelope like any other function.
- **Rate-limited by default** (`limited=True`): a per-`(topic, sub_topic)` cooldown stops repeated failures from flooding alerts.
- The notification is produced onto a `"notification"` queue for an external notification service to deliver.

## Notification handling

A `notification_service.process_notification(...)` (Tina4 side uses `Log`) builds the notification, gates it, and produces it:

- **`SUPPRESS_NOTIFICATIONS`** env flag short-circuits sending entirely.
- **Per-type cooldown** (`limited=True`): a DB-backed row (e.g. `NotificationSentEntry` with `notification_type` + `last_notification`) is checked against `NOTIFICATION_COOLDOWN_SEC`; inside the window → skip, otherwise update the timestamp and send.
- Produces the **raw** notification payload (no queue envelope) so the external notification-service reads `notification_data.topic` directly.
- Every helper is wrapped so a notification failure never breaks the caller — log it and move on.

## Rule of thumb
An error path has two jobs: return the `500` envelope so the caller gets a clean response, and raise a notification so a human finds out — but never let the notification path (or its cooldown bookkeeping) throw back into the request. Errors are logged **and** surfaced; cooldowns keep that from becoming noise.
