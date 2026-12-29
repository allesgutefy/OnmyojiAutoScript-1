# This Python file uses the following encoding: utf-8
# 赴灵征战（限时活动）：契灵讨伐挑战循环 + 奖励处理
from time import sleep

from module.base.timer import Timer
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
        # 进入活动主界面
        if not self.appear(self.I_CHECK):
            self.ui_click(self.I_ENTRY, stop=self.I_CHECK, interval=3, timeout=30)
        # 进入契灵讨伐
        self.ui_click(self.I_TAFA, stop=self.I_CHALLENGE, interval=3, timeout=30)
        # 挑战循环
        win_count = 0
        for i in range(attempts):
            logger.info(f'FuLingBattle challenge {i + 1}/{attempts}')
            if not self.start_battle():
                logger.warning('Cannot enter battle, stop challenge loop')
                if self.is_in_battle():
                    logger.info('Battle seems in progress, wait it finish')
                    strategies, options = self.loadout_from_config(self.get_general_battle_conf())
                    options['completion'].check_imgs = [self.I_CHALLENGE]
                    with battle_wait_strategy(**strategies), battle_wait_options(**options):
                        self.battle_wait()
                break
            if self.battle_run():
                win_count += 1
                logger.info(f'FuLingBattle win count: {win_count}')
        # TODO: 次数奖励领取方式待确认（自动发放/点击宝箱），确认后补全
        self.set_next_run(task='FuLingBattle', finish=True, success=True)
        raise TaskEnd('FuLingBattle')

    def get_general_battle_conf(self) -> config_general_battle.GeneralBattleConfig:
        return self.config.fu_ling_battle.battle

    def start_battle(self) -> bool:
        """点击挑战并等待进入战斗"""
        click_times, max_times = 0, 10
        timer = Timer(90)
        timer.start()
        while 1:
            self.screenshot()
            if self.is_in_battle(False):
                return True
            if timer.reached() or click_times >= max_times:
                return False
            if (self.appear_then_click(self.I_UI_CONFIRM_SAMLL, interval=1) or
                    self.appear_then_click(self.I_UI_CONFIRM, interval=1)):
                continue
            if self.appear(self.I_CHALLENGE, interval=1) and self.appear_then_click(self.I_CHALLENGE, interval=2):
                click_times += 1
                logger.info(f'Click challenge, remain times[{max_times - click_times}]')
                sleep(2)

    def battle_run(self) -> bool:
        """运行战斗，完成后回到契灵讨伐界面"""
        strategies, options = self.loadout_from_config(self.get_general_battle_conf())
        options['completion'].check_imgs = [self.I_CHALLENGE]
        with battle_wait_strategy(**strategies), battle_wait_options(**options):
            win = self.battle_wait()
        return win


if __name__ == '__main__':
    from module.config.config import Config
    from module.device.device import Device

    c = Config('oas1')
    d = Device(c)
    t = ScriptTask(c, d)

    t.run()
