from django.dispatch import receiver
from django.utils.translation import gettext, gettext_lazy as _  # NoQA
from pretix.base.signals import (
    event_live_issues,
    logentry_display,
    register_payment_providers,
)

from .apps import PluginApp


@receiver(register_payment_providers, dispatch_uid="payment_worldlinedirect")
def register_payment_provider(sender, **kwargs):
    from .paymentmethods import payment_method_classes

    return payment_method_classes


@receiver(
    signal=logentry_display, dispatch_uid="payment_worldlinedirect_logentry_display"
)
def logentry_display(sender, logentry, **kwargs):
    if logentry.action_type != "pretix_worldlinedirect.worldlinedirect.event":
        return

    return _("Worldline Direct reported an event")


@receiver(event_live_issues, dispatch_uid="payment_worldline_event_live")
def event_live_issues_worldlinedirect(sender, **kwargs):
    if sender.settings.payment_worldlinedirect__enabled:
        if (
            not sender.settings.region
            and not sender.settings.invoice_address_from_country
        ):
            return _(
                "The payment method {payment_provider} requires a configured event region or a country of origin for invoices.".format(
                    payment_provider=PluginApp.verbose_name
                )
            )
