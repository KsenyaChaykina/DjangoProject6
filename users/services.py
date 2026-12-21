import stripe
from forex_python.converter import CurrencyRates

from config.settings import STRIPE_API_KEY

stripe.api_key = STRIPE_API_KEY


def convert_rub_from_usd(amount):
    """ Конвертирует сумму из рублей в доллары. """
    c = CurrencyRates()
    rate = c.get_rate('RUB', 'USD')
    return int(float(amount) * rate)


def create_stripe_price(amount):
    """ Создает цену. """

    return stripe.Price.create(
        currency='usd',
        unit_amount=amount * 100,
        product_data={'name': 'Payment'},
    )


def create_stripe_session(price):
    session = stripe.checkout.Session.create(
        success_url="https://127.0.0.1:8000/",
        line_items=[{"price": price.id, "quantity": 1}],
        mode="payment",
    )
    return session.id, session.url
