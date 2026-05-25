#8-m
class Movie:
    def __init__(self, title, year):
        self.title = title
        self.__year = year
        
    @property
    def year(self):
        return self.__year
    
    @year.setter
    def year(self, new_year):
        self.__year = new_year
        
m1 = Movie("Adventure", 2027)
print(m1.year)

res = m1.year
print(res)

m1.year = 2029
print(m1.year)
