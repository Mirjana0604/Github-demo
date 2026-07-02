from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, create_engine

engine = create_engine("sqlite:///Baza.db")

class Base(DeclarativeBase):
        pass

class Users(Base):
    __tablename__ = "users_table"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(50))

class Products(Base):
    __tablename__ = "products"
    id: Mapped[int]=mapped_column(primary_key=True)
    product_name: Mapped[str] = mapped_column(String(50))
    quantity: Mapped[int] = mapped_column(Integer())
    price: Mapped[int] = mapped_column(Integer())

Base.metadata.create_all(engine)

