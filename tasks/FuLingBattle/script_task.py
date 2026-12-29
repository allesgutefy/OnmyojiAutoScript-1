# This Python file uses the following encoding: utf-8
# 赴灵征战（限时活动）：流程骨架，待活动界面素材与流程说明后补全
from module.exception import TaskEnd
from module.logger import logger

from tasks.Component.GeneralBattle.battle_wait import battle_wait_strategy, battle_wait_options
from tasks.Component.GeneralBattle.battle import Battle
from tasks.Component.GeneralBattle import config_general_battle
from tasks.Component.BaseActivity.base_activity import BaseActivity
from tasks.GameUi.game_ui import GameUi
from tasks.GameUi.page import page_main

from tasks.FuLingBattle.assets import FuLingBattleAssets


class ScriptTask(GameUi, Battle, BaseActivity, FuLingBattleAssets):

    def run(self) -> None:
        config = self.config.fu_ling_battle.fu_ling_battle_config
        attempts = config.fu_ling_attempts
        logger.hr('FuLingBattle', level=1)
        self.get_current_page()
        self.goto_page(page_main)
        # TODO: 进入赴灵征战活动界面（待素材 I_ENTRY / I_CHECK）
        # TODO: 挑战循环（次数取自配置 fu_ling_attempts）
        # TODO: 领取奖励
        logger.warning('FuLingBattle: 流程待补全（素材未采集），跳过本次运行')
        self.set_next_run(task='FuLingBattle', finish=True, success=True)
        raise TaskEnd('FuLingBattle')

    def get_general_battle_conf(self) -> config_general_battle.GeneralBattleConfig:
        return self.config.fu_ling_battle.battle


if __name__ == '__main__':
    from module.config.config import Config
    from module.device.device import Device

    c = Config('oas1')
    d = Device(c)
    t = ScriptTask(c, d)

    t.run()
