

from .Database import Base
from sqlalchemy import Column,Integer,String,Boolean, text , DateTime

#sqlalchemy used to create table columns and their data types. We need to create a class for each table in the database. The class should inherit from the Base class which is created in the Database.py file. The class should have a __tablename__ attribute which is the name of the table in the database. The class should have attributes for each column in the table. The attributes should be instances of the Column class which is imported from sqlalchemy. The Column class takes the data type of the column as an argument. The data types are imported from sqlalchemy. The data types are Integer, String, Boolean, DateTime, Float, etc. We can also set the primary key, nullable, default value, etc. for each column using the Column class.
class Post(Base):
    __tablename__= "posts2"
    id = Column(Integer,primary_key=True,nullable=False)
    title= Column(String,nullable=False)
    content= Column(String,nullable=False)
    published= Column(Boolean,server_default='True',nullable=False)
    created_at=Column(DateTime(timezone=True),nullable=False,server_default=text('now()'))
#Everytime our application reloads a it checks for posts2 table in the database. If it does not exist, it will create a new table with the name posts2 and the columns id, title, content, published. If the table already exists, it will not create a new table.
#Sqlalchemy is not meant for database migrations. 
#Say if made any chnages in our existing table, we need to delete the existing table and create a new table with the same name and the new columns. This is not a good practice as we will lose all the data in the existing table. To avoid this, we can use alembic which is a database migration tool for sqlalchemy. Alembic allows us to create migrations for our database tables. We can create a migration for our posts2 table and apply it to the database. This way we can keep our existing data in the table and also make changes to the table structure.