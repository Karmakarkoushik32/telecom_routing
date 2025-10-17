from sqlalchemy import Column, BigInteger, String, ForeignKey, Index, Enum, DateTime, func
from sqlalchemy.dialects.postgresql import JSONB
from geoalchemy2 import Geometry
from app.database import Base
from sqlalchemy.orm import relationship
import enum


class Project(Base):
    __tablename__ = "projects"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    name = Column(String, unique=True)

    layers = relationship(
        "Layer",
        back_populates="project",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class GeometryType(enum.Enum):
    point = "point"
    line = "line"
    polygon = "polygon"


class Layer(Base):
    __tablename__ = "layers"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    name = Column(String)
    project_f_key = Column(
        BigInteger, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False
    )
    geometry_type = Column(
        Enum(GeometryType, name="geometry_type_enum"), nullable=False
    )
    project = relationship("Project", back_populates="layers")

    # Automatically set current timestamp on insertion
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    
    # Automatically set current timestamp on update
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)


class Point(Base):
    __tablename__ = "points"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    layer_f_key = Column(
        BigInteger, ForeignKey("layers.id", ondelete="CASCADE"), nullable=False
    )
    project_f_key = Column(
        BigInteger, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False
    )
    geometry = Column(Geometry(geometry_type="POINT", srid=4326))
    attributes = Column(JSONB)

    __table_args__ = (
        Index("idx_points_attributes_gin", "attributes", postgresql_using="gin"),
    )


class Line(Base):
    __tablename__ = "lines"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    layer_f_key = Column(
        BigInteger, ForeignKey("layers.id", ondelete="CASCADE"), nullable=False
    )
    project_f_key = Column(
        BigInteger, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False
    )
    geometry = Column(Geometry(geometry_type="LINESTRING", srid=4326))
    attributes = Column(JSONB)

    __table_args__ = (
        Index("idx_lines_attributes_gin", "attributes", postgresql_using="gin"),
    )


class Polygon(Base):
    __tablename__ = "polygons"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    layer_f_key = Column(
        BigInteger, ForeignKey("layers.id", ondelete="CASCADE"), nullable=False
    )
    project_f_key = Column(
        BigInteger, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False
    )
    geometry = Column(Geometry(geometry_type="POLYGON", srid=4326))
    attributes = Column(JSONB)

    __table_args__ = (
        Index("idx_polygons_attributes_gin", "attributes", postgresql_using="gin"),
    )
