#!/usr/bin/env python3
"""Module that returns students sorted by average score"""


def top_students(mongo_collection):
    """Return all students in mongo_collection sorted by average score,
    each with its average under the key averageScore"""
    return list(mongo_collection.aggregate([
        {"$addFields": {"averageScore": {"$avg": "$topics.score"}}},
        {"$sort": {"averageScore": -1}}
    ]))
