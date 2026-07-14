from marshmallow import fields
from app.schemas import ma


class ProductRequestSchema(ma.SQLAlchemyAutoSchema):
    from app.schemas.user import UserSchema
    from app.schemas.offer import OfferSchema

    client = fields.Nested(UserSchema, dump_only=True)
    offers = fields.List(fields.Nested(OfferSchema), dump_only=True)

    class Meta:
        from app.models.product_request import ProductRequest
        model = ProductRequest
        load_instance = True
        sqla_session = None
        include_fk = True
