"""
python will intreact with postgressql directly  without andy FAStapi routes or endpoints.
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text,Column,String,Integer
from sqlalchemy.orm import DeclarativeBase,sessionmaker

#step 1-get url from .env file
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
print(DATABASE_URL)

#step 2 engine =the road to database
engine=create_engine(DATABASE_URL)
with engine.connect() as conn:
    version=conn.execute(text("SELECT version()"))
    print(f"Conneted to {version}")

"""
declarativebase -> sqlalchemy's parent class that gives "table powers" we make our own base once,and every table inherits from it.
like pydanti:Basemodel give validation
Base:give table powers
""" 

class Base(DeclarativeBase):
    pass
class StudentDB(Base):
    __tablename__="student_records"
    id =Column(String(50),primary_key=True)
    name =Column(String(50),nullable=False)
    age =Column(Integer,nullable=False)
    course =Column(String(50),nullable=False)
    marks =Column(Integer,nullable=False)
    email =Column(String(100),unique=True,nullable=False)
#bind=engine->attach to:create table inside database
Base.metadata.create_all(bind=engine)  

#step 4:create seesion ONE VISIT,OPEN,DO WORK, CLOSE
SessionLocal=sessionmaker(bind=engine)

db=SessionLocal()

if db.get(StudentDB, "S001") is None:
    db.add(StudentDB(id="S001",
                     name="Aarav Sharma",
                     age=25,
                     course = "Python",
                     marks=80,
                     email="Arav@example.com"))
    db.commit()


#Read it Back
"""for i in db.query(StudentDB).all():
    print(i.id, i.name, i.age, i.marks, i.course, i.email)"""


#Update
aarav = db.get(StudentDB, "S001")
aarav.course = "Django"
db.commit()
print(aarav.marks)
print(aarav.course)

   