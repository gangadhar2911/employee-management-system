from sqlalchemy import Column, Boolean


class SoftDeleteMixin:
    is_deleted = Column(
        Boolean,
        default=False
    )

    def soft_delete(self):
        self.is_deleted = True