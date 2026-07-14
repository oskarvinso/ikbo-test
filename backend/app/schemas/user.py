from app.schemas import ma


class UserSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        from app.models.user import User
        model = User
        load_instance = True
        sqla_session = None
        exclude = ("password_hash",)
