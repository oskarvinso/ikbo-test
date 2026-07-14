from marshmallow import fields
from app.schemas import ma


class CounterOfferSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        from app.models.counter_offer import CounterOffer
        model = CounterOffer
        load_instance = True
        sqla_session = None
        include_fk = True


class OfferSchema(ma.SQLAlchemyAutoSchema):
    counter_offers = fields.List(fields.Nested(CounterOfferSchema), dump_only=True)

    class Meta:
        from app.models.offer import Offer
        model = Offer
        load_instance = True
        sqla_session = None
        include_fk = True
