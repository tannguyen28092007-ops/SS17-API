from sqlalchemy.orm import declarative_base,sessionmaker,relationship
from sqlalchemy import create_engine,Column,Integer,String,Float,ForeignKey,Table


DATABASE_URL ="mysql+pymysql://root:123456@localhost:3306/tablename"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine,autoflush=False,autocommit=False)
Base = declarative_base()
package_truck = Table(
    "package_truck",
    Base.metadata,
    Column("package_id",ForeignKey("packages.id"),primary_key=True),
    Column("truck_id",ForeignKey("trucks.id"),primary_key=True)
)
# class Base(DeclarativeBase):
#     pass


class Warehouse(Base):
    __tablename__ = "warehouses"
    id = Column(Integer,primary_key=True)
    warehouse_name = Column(String(100),nullable=False)
    location = Column(String(255),nullable=False)
    
    # mối quan hẹ : 1 nhà kho có thế chưa nhièu kiện hàng
    packages = relationship("Package",back_populates="warehouse")
class Package(Base):
    __tablename__ = "packages"
    id = Column(Integer,primary_key=True)
    package_code = Column(String(10),nullable=False,unique=True)
    weight = Column(Float,nullable=False)
    
    warehouse_id = Column(Integer,ForeignKey("warehouses.id"))
    
    warehouse = relationship("Warehouse",back_populates="packages")
    waybill = relationship("Waybill",back_populates="package",uselist=False,cascade="all, delete-orphan")
    trucks = relationship("Truck",secondary= package_truck,back_populates="packages")
class Waybill(Base):
    __tablename__ = "waybill"
    id = Column(Integer,primary_key=True)
    tracking_number = Column(String(100),nullable=False)
    shipping_status = Column(String(100),nullable=False)
    
    # package_id: Khóa ngoại liên kết tới bảng Kiện hàng, bắt buộc có ràng buộc duy nhất (unique=True) để đảm bảo tính độc bản.
    package_id = Column(Integer,ForeignKey("packages.id"),nullable=False,unique=True)
    package = relationship("Package",back_populates="waybill",uselist=False,cascade="all, delete-orphan")
    
class Truck(Base):
    __tablename__ = "trucks"
    id = Column(Integer,primary_key=True)
    license_plate = Column(String(10),nullable=False)
    
    packages = relationship("Package",secondary=package_truck,back_populates="trucks")