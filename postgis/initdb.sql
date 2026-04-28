
-- Activar PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;

-- Crear schema
CREATE SCHEMA IF NOT EXISTS parque_natural;

SET search_path TO parque_natural, public;

-- TABLE 1
CREATE TABLE points_of_interest (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    type VARCHAR(50),
    description TEXT,
    altitude NUMERIC,
    accessibility VARCHAR(50),
    geom geometry(POINT, 25830)
);

-- TABLE 2
CREATE TABLE trails (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    difficulty VARCHAR(50),
    length_km NUMERIC,
    estimated_time VARCHAR(50),
    surface_type VARCHAR(50),
    geom geometry(LINESTRING, 25830)
);

-- TABLE 3
CREATE TABLE zones (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    zone_type VARCHAR(50),
    protection_level VARCHAR(50),
    area NUMERIC,
    description TEXT,
    geom geometry(POLYGON, 25830)
);