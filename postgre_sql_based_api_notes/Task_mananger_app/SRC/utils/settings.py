from pathlib import Path
from pydantic_settings import BaseSettings,SettingsConfigDict
BASE_DIR = Path(__file__).resolve().parents[2]
class Setting_class(BaseSettings):
    model_config=SettingsConfigDict(env_file=BASE_DIR/".env",extra="ignore")
    DB_connection:str
    SECRET_KEY:str
    ALGORITHM:str
    EXP_TIME:int
final_setting=Setting_class()