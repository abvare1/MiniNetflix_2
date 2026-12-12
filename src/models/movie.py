"""Movie entity of the Mini Netflix system (specification section 3).

A movie stores exactly the fields required by the project statement:

    movie_id     -- integer in [1, 100000]
    name         -- movie title (a single token in the input format)
    category     -- genre/category (a single token in the input format)
    release_year -- integer year of release
    rating       -- float value in [0, 10]
    views        -- number of times the movie has been watched; starts at 0
"""


def format_rating(value):
    """Render a rating the way the specification's examples do.

    8.6 -> "8.6", 8.0 -> "8", 7.5 -> "7.5".  The ``%g`` conversion drops
    trailing zeros so the output matches the samples exactly.
    """
    return "%g" % value


class Movie:
    """One movie of the catalog."""

    def __init__(self, movie_id, name, category, release_year, rating):
        self.movie_id = movie_id
        self.name = name
        self.category = category
        self.release_year = release_year
        self.rating = rating
        self.views = 0

    def info_line(self):
        """Full information line, used by FindMovie and UndoWatch.

        Example: ``id: 2, name: Inception, category: SciFi, year: 2010,
        rating: 8.8, views: 0``.
        """
        return ("id: {}, name: {}, category: {}, year: {}, rating: {}, views: {}"
                .format(self.movie_id, self.name, self.category,
                        self.release_year, format_rating(self.rating),
                        self.views))

    def catalog_line(self):
        """Compact line, used by PrintCatalogSorted, PrintHistory and SortMovies.

        Example: ``1: Interstellar (2014) - 8.6``.
        """
        return "{}: {} ({}) - {}".format(self.movie_id, self.name,
                                         self.release_year,
                                         format_rating(self.rating))

    def metric_value(self, metric):
        """Numeric value of ``metric`` ("rating" or "views")."""
        if metric == "views":
            return self.views
        return self.rating

    def metric_text(self, metric):
        """Display value of ``metric`` ("rating" or "views")."""
        if metric == "views":
            return str(self.views)
        return format_rating(self.rating)

    def __repr__(self):
        return "Movie(movie_id={}, name={!r})".format(self.movie_id, self.name)
