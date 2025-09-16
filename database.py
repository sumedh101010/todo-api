from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

ssl_ca_path = r"C:\Users\sumed\OneDrive\Desktop\interview\isrgrootx1.pem"

# Use pymysql driver instead of mysqldb
database_url = (
    "mysql+pymysql://6nMNSnHFyk2eeWH.root:ZYzb7JWDQ2SfmiPY"
    "@gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/test"
)

engine = create_engine(
    database_url,
    connect_args={
        "ssl": {"ca": ssl_ca_path}  # pymysql expects "ssl" dict
    },
    pool_pre_ping=True  # avoids "MySQL Connection not available"
)

SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()
