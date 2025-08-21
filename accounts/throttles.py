from rest_framework.throttling import ScopedRateThrottle

class StrictProfileThrottle(ScopedRateThrottle):
    scope = 'profile_strict'