# This Python file uses the following encoding: utf-8
# @author runhey
# github https://github.com/runhey
from pydantic import BaseModel, Field

from tasks.Component.config_scheduler import Scheduler
from tasks.Component.config_base import ConfigBase
from tasks.Component.GeneralBattle.config_general_battle import GeneralBattleConfig


class FuLingBattleConfig(BaseModel):
    fu_ling_attempts: int = Field(default=1, description='fu_ling_attempts_help')


class FuLingBattle(ConfigBase):
    scheduler: Scheduler = Field(default_factory=Scheduler)
    fu_ling_battle_config: FuLingBattleConfig = Field(default_factory=FuLingBattleConfig)
    battle: GeneralBattleConfig = Field(default_factory=GeneralBattleConfig)
