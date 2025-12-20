"""
大数定律演示器核心逻辑
Law of Large Numbers Demonstrator Core Logic
"""

import numpy as np
from typing import Dict, List, Tuple, Any


class LLDemonstrator:
    """大数定律演示器"""

    def __init__(self):
        self.experiments = {
            "抛硬币 (伯努利分布)": {
                "description": "模拟抛硬币实验，正面朝上为1，反面朝上为0，理论期望为0.5",
                "func": self._coin_flip,
                "theoretical_mean": 0.5
            },
            "掷骰子 (均匀分布)": {
                "description": "模拟掷骰子实验，结果为1-6，理论期望为3.5",
                "func": self._dice_roll,
                "theoretical_mean": 3.5
            },
            "正态分布": {
                "description": "模拟正态分布随机抽样，均值为0，标准差为1，理论期望为0",
                "func": self._normal_dist,
                "theoretical_mean": 0
            }
        }

    def _coin_flip(self, size: int) -> np.ndarray:
        """模拟抛硬币实验"""
        return np.random.binomial(n=1, p=0.5, size=size)

    def _dice_roll(self, size: int) -> np.ndarray:
        """模拟掷骰子实验"""
        return np.random.randint(low=1, high=7, size=size)

    def _normal_dist(self, size: int) -> np.ndarray:
        """模拟正态分布随机抽样"""
        return np.random.normal(loc=0, scale=1, size=size)

    def get_available_experiments(self) -> List[str]:
        """获取可用的实验列表"""
        return list(self.experiments.keys())

    def get_experiment_info(self, experiment_name: str) -> Dict[str, Any]:
        """获取实验信息"""
        if experiment_name not in self.experiments:
            raise ValueError(f"不支持的实验: {experiment_name}")
        return self.experiments[experiment_name]

    def run_experiment(self, experiment_name: str, num_trials: int) -> Tuple[np.ndarray, Dict[str, Any]]:
        """
        运行大数定律实验

        Args:
            experiment_name: 实验名称
            num_trials: 模拟次数

        Returns:
            cumulative_means: 累积均值序列
            stats: 统计信息字典
        """
        experiment_info = self.get_experiment_info(experiment_name)
        sample_func = experiment_info["func"]
        theoretical_mean = experiment_info["theoretical_mean"]

        # 生成所有试验数据
        samples = sample_func(size=num_trials)

        # 计算累积均值
        cumulative_means = np.cumsum(samples) / np.arange(1, num_trials + 1)

        # 计算统计信息
        final_mean = cumulative_means[-1]
        absolute_error = abs(final_mean - theoretical_mean)
        relative_error = absolute_error / abs(theoretical_mean) if theoretical_mean != 0 else absolute_error

        stats = {
            "theoretical_mean": theoretical_mean,
            "final_mean": final_mean,
            "absolute_error": absolute_error,
            "relative_error": relative_error,
            "num_trials": num_trials,
            "experiment_name": experiment_name
        }

        return cumulative_means, stats
