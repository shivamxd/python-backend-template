from sqlalchemy import URL
from sqlalchemy.ext.asyncio import create_async_engine

from app.services.config.configurations import get_config_value


async def get_async_db_engine():
    db_url = URL.create(
        drivername='postgresql+psycopg',
        username=get_config_value('db_username'),
        password=get_config_value('db_password'),
        host=get_config_value('db_host'),
        port=int(get_config_value('db_port')),
        database=get_config_value('db_name')
    )

    engine = create_async_engine(db_url)
    return engine
