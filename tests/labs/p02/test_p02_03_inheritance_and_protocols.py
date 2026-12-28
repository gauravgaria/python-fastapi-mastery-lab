import pytest


def test_email_and_sms(impl):
    assert impl.EmailNotifier("a@x.io").send("hi") == "email to a@x.io: hi"
    assert impl.SmsNotifier("555").send("x" * 200) == "sms to 555: " + "x" * 160
    with pytest.raises(TypeError):
        impl.Notifier()


def test_audited_notifier_extends_email(impl):
    notifier = impl.AuditedEmailNotifier("a@x.io")
    assert notifier.send("hi") == "email to a@x.io: hi"
    assert notifier.audit_log == ["hi"]


def test_cooperative_super_chain(impl):
    assert impl.Handler().describe() == ["handler", "logging", "retry", "base"]
    assert impl.RetryMixin().describe() == ["retry", "base"]


def test_mro_names(impl):
    assert impl.mro_names(impl.Handler) == [
        "Handler",
        "LoggingMixin",
        "RetryMixin",
        "BaseHandler",
        "object",
    ]


def test_broadcast_accepts_structural_types(impl):
    class Webhook:
        def send(self, message: str) -> str:
            return f"webhook: {message}"

    assert impl.broadcast([Webhook(), impl.SmsNotifier("1")], "m") == ["webhook: m", "sms to 1: m"]
    assert impl.broadcast([], "m") == []
