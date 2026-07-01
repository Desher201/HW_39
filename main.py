class Movie:
    def __init__(self, title:str, director:str,rating:float,year:int,genres:tuple[str,...],actors:tuple[str,...],comments:list[str]):
        self.__title = title
        self.__director = director
        self.__rating = rating
        self.__year = year
        self.__genres = genres
        self.__actors = actors
        self.__comments = comments
    @property
    def title(self):
        return self.__title
    @property
    def director(self):
        return self.__director
    @property
    def rating(self):
        return self.__rating
    @property
    def year(self):
        return self.__year
    @property
    def genres(self):
        return self.__genres
    @property
    def actors(self):
        return self.__actors
    @property
    def comments(self):
        return self.__comments
    @title.setter
    def title(self,value:str):
        self.__title = value
    @year.setter
    def year(self,value:int):
        self.__year = value
    @rating.setter
    def rating(self,value:float):
        self.__rating = value
    @comments.deleter
    def comments(self):
        self.__comments = []
movie1 = Movie(
    title="Inception",
    director="Christopher Nolan",
    year=2010,
    rating=8.8,
    genres=("Sci-Fi", "Thriller"),
    actors=("Leonardo DiCaprio", "Joseph Gordon-Levitt"),
    comments=["Amazing movie!", "Mind-blowing"]
)

movie2 = Movie(
    title="Interstellar",
    director="Christopher Nolan",
    year=2014,
    rating=8.6,
    genres=("Sci-Fi", "Drama"),
    actors=("Matthew McConaughey", "Anne Hathaway"),
    comments=["Masterpiece", "Emotional"]
)
print(movie1.title)
print(movie1.director)
print(movie1.year)
print(movie1.rating)
print(movie1.genres)
print(movie1.actors)
print(movie1.comments)
print("="*100)
print(movie1.title)
print(movie1.year)
print(movie1.rating)
print("="*100)
del movie1.comments
print(movie1.comments)
