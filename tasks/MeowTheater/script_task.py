# This Python file uses the following encoding: utf-8
# 喵喵剧场（限时活动）：巡回演出挑战 + 奖励领取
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

from tasks.MeowTheater.assets import MeowTheaterAssets


class ScriptTask(GameUi, Battle, BaseActivity, MeowTheaterAssets):

    def run(self) -> None:
        config = self.config.meow_theater.meow_theater_config
        attempts = config.meow_attempts
        logger.hr('MeowTheater', level=1)
        self.get_current_page()
        self.goto_page(page_main)
        # 进入活动主界面
        if not self.appear(self.I_CHECK):
            self.ui_click(self.I_ENTRY, stop=self.I_CHECK, interval=3, timeout=30)
        # 进入巡回演出
        self.ui_click(self.I_TOUR, stop=self.I_CHALLENGE, interval=3, timeout=30)
        # 挑战循环
        win_count = 0
        for i in range(attempts):
            logger.info(f'MeowTheater challenge {i + 1}/{attempts}')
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
                logger.info(f'MeowTheater win count: {win_count}')
        # 领取挂机奖励（巡回演出界面）
        self.claim_reward(self.I_IDLE_REWARD, '挂机奖励')
        # 回活动主界面，领取演出奖励
        self.ui_click(self.I_UI_BACK_YELLOW, stop=self.I_CHECK, interval=2, timeout=20)
        self.claim_reward(self.I_MEOW_REWARD, '演出奖励')
        self.set_next_run(task='MeowTheater', finish=True, success=True)
        raise TaskEnd('MeowTheater')

    def get_general_battle_conf(self) -> config_general_battle.GeneralBattleConfig:
        return self.config.meow_theater.battle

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
            if self.appear(self.I_SHOP_CHECK) or self.appear(self.I_SHOP_CLOSE):
                self.close_shop()
                continue
            if self.appear(self.I_MS_CHECK):
                self.close_milestone()
                continue
            if (self.appear_then_click(self.I_UI_CONFIRM_SAMLL, interval=1) or
                    self.appear_then_click(self.I_UI_CONFIRM, interval=1)):
                continue
            if self.appear(self.I_CHALLENGE, interval=1) and self.appear_then_click(self.I_CHALLENGE, interval=2):
                click_times += 1
                logger.info(f'Click challenge, remain times[{max_times - click_times}]')
                sleep(2)

    def battle_run(self) -> bool:
        """运行战斗，完成后回到巡回演出界面"""
        strategies, options = self.loadout_from_config(self.get_general_battle_conf())
        options['completion'].check_imgs = [self.I_CHALLENGE]
        with battle_wait_strategy(**strategies), battle_wait_options(**options):
            win = self.battle_wait()
        return win

    def claim_reward(self, button, name: str) -> None:
        """点击奖励按钮并处理领取弹窗"""
        logger.info(f'Claim {name}')
        self.close_shop()
        self.close_milestone()
        if not self.appear_then_click(button, interval=2):
            logger.warning(f'{name} button not found')
            return
        timer = Timer(20)
        timer.start()
        while 1:
            self.screenshot()
            if self.appear(button):
                return
            if timer.reached():
                logger.warning(f'{name} claim timeout')
                return
            if (self.appear_then_click(self.I_UI_CONFIRM_SAMLL, interval=1) or
                    self.appear_then_click(self.I_UI_CONFIRM, interval=1)):
                continue

    def close_shop(self) -> None:
        """关闭商店弹窗（战斗结算后偶发弹出，会挡住点击）"""
        timer = Timer(15)
        timer.start()
        while 1:
            self.screenshot()
            if not (self.appear(self.I_SHOP_CHECK) or self.appear(self.I_SHOP_CLOSE)):
                return
            if timer.reached():
                logger.warning('Shop popup close timeout')
                return
            logger.info('Close shop popup')
            self.appear_then_click(self.I_SHOP_CLOSE, interval=2)

    def close_milestone(self) -> None:
        """关闭里程碑弹窗（放置收益提升等，点击空白处关闭）"""
        timer = Timer(15)
        timer.start()
        while 1:
            self.screenshot()
            if not self.appear(self.I_MS_CHECK):
                return
            if timer.reached():
                logger.warning('Milestone popup close timeout')
                return
            logger.info('Close milestone popup')
            self.click(self.C_BLANK, interval=1.5)


if __name__ == '__main__':
    from module.config.config import Config
    from module.device.device import Device

    c = Config('oas1')
    d = Device(c)
    t = ScriptTask(c, d)

    t.run()
