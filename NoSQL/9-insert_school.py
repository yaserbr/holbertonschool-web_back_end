#!/usr/bin/env python3
"""Module that inserts a document in a MongoDB collection"""


def insert_school(mongo_collection, **kwargs):
    """Insert a new document built from kwargs into mongo_collection
    and return its new _id"""
    return mongo_collection.insert_one(kwargs).inserted_id
