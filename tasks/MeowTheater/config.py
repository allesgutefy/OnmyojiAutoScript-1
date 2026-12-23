# This Python file uses the following encoding: utf-8
# @author runhey
# github https://github.com/runhey
from pydantic import BaseModel, Field

from tasks.Component.config_scheduler import Scheduler
from tasks.Component.config_base import ConfigBase


class MeowTheaterConfig(BaseModel):
    meow_attempts: int = Field(default=1, description='喵喵剧场演出场次数，跑完自动领取奖励')


class MeowTheater(ConfigBase):
    scheduler: Scheduler = Field(default_factory=Scheduler)
    meow_theater_config: MeowTheaterConfig = Field(default_factory=MeowTheaterConfig)
