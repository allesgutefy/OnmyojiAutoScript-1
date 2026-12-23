# This Python file uses the following encoding: utf-8
# @author runhey
# github https://github.com/runhey
from pydantic import BaseModel, Field

from tasks.Component.config_scheduler import Scheduler
from tasks.Component.config_base import ConfigBase
from tasks.Component.GeneralBattle.config_general_battle import GeneralBattleConfig


class MeowTheaterConfig(BaseModel):
    meow_attempts: int = Field(default=1, description='meow_attempts_help')


class MeowTheater(ConfigBase):
    scheduler: Scheduler = Field(default_factory=Scheduler)
    meow_theater_config: MeowTheaterConfig = Field(default_factory=MeowTheaterConfig)
    battle: GeneralBattleConfig = Field(default_factory=GeneralBattleConfig)
