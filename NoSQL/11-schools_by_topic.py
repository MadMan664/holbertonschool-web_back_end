#!/usr/bin/env python3
"""Module that finds the schools teaching a given topic in MongoDB."""


def schools_by_topic(mongo_collection, topic):
    """Return the list of schools that have the given topic."""
    return list(mongo_collection.find({"topics": topic}))
