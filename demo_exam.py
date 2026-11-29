class Movie:
    def movie_details(self,mov_name,director,release_year,rating):
        self.mov_name = mov_name
        self.director = director
        self.release_year = release_year
        self.rating = rating
    def display(self):
        print("Movie name:",self.mov_name)
        print("Director:",self.director)
        print("Release Year:",self.release_year)
        print("Rating:",self.rating)
m1 = Movie()
m1.movie_details("Example Movie","Raj",2025,8.5)
m1.display()    