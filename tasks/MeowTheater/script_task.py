# This Python file uses the following encoding: utf-8
# @author runhey
# github https://github.com/runhey
from module.exception import TaskEnd
from module.logger import logger

from tasks.GameUi.game_ui import GameUi
from tasks.GameUi.page import page_main
from tasks.MeowTheater.assets import MeowTheaterAssets


class ScriptTask(GameUi, MeowTheaterAssets):

    def run(self) -> None:
        """
        喵喵剧场：进入活动 -> 连续演出 -> 领取奖励 -> 退出
        流程骨架；界面素材采集到位后补全识别与点击逻辑
        """
        logger.hr('Start MeowTheater', level=1)
        self.goto_page(page_main)
        # TODO: 素材到位后补全——进入喵喵剧场、执行演出、领奖、退出
        logger.warning('喵喵剧场素材尚未采集，本次仅登记调度，流程待补全')
        self.set_next_run(task='MeowTheater', success=True)
        raise TaskEnd
