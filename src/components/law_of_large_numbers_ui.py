"""
大数定律演示器界面组件
Law of Large Numbers Demonstrator UI Component
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from ..utils.law_of_large_numbers import LLDemonstrator


def render_law_of_large_numbers():
    """渲染大数定律演示器界面"""

    st.title("📈 大数定律演示器")
    st.markdown("---")

    # 创建演示器实例
    demonstrator = LLDemonstrator()

    # 侧边栏控制面板
    with st.sidebar:
        st.header("⚙️ 实验参数设置")

        # 选择实验类型
        experiment_name = st.selectbox(
            "选择实验类型",
            options=demonstrator.get_available_experiments(),
            help="选择要演示的随机实验类型"
        )

        # 调整模拟次数
        num_trials = st.slider(
            "模拟次数",
            min_value=10,
            max_value=10000,
            value=1000,
            step=10,
            help="设置模拟的总次数，范围10-10000"
        )

        # 开始实验按钮
        if st.button("🚀 开始实验", type="primary"):
            st.session_state.run_experiment = True

        # 显示实验描述
        st.markdown("### 📝 实验说明")
        st.info(demonstrator.get_experiment_info(experiment_name)["description"])

    # 主要内容区域
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("📊 实验结果可视化")

        # 检查是否需要运行实验
        if hasattr(st.session_state, 'run_experiment') and st.session_state.run_experiment:

            try:
                # 运行实验
                cumulative_means, stats = demonstrator.run_experiment(
                    experiment_name, num_trials
                )

                # 创建可视化图表
                fig = create_lln_visualization(cumulative_means, stats)

                # 显示图表
                st.plotly_chart(fig, use_container_width=True)

                # 存储结果到session state
                st.session_state.last_lln_results = {
                    'cumulative_means': cumulative_means,
                    'stats': stats
                }

            except Exception as e:
                st.error(f"实验过程中出现错误: {str(e)}")

            # 重置实验标志
            st.session_state.run_experiment = False

        elif hasattr(st.session_state, 'last_lln_results'):
            # 显示上次的结果
            results = st.session_state.last_lln_results
            fig = create_lln_visualization(
                results['cumulative_means'],
                results['stats']
            )
            st.plotly_chart(fig, use_container_width=True)

        else:
            # 显示说明
            st.info("👈 请在左侧设置参数并点击'开始实验'按钮来查看大数定律的效果")

    with col2:
        st.subheader("📊 统计信息")

        if hasattr(st.session_state, 'last_lln_results'):
            stats = st.session_state.last_lln_results['stats']
            display_lln_statistics(stats)
        else:
            st.info("运行实验后将显示详细的统计信息")


def create_lln_visualization(cumulative_means: np.ndarray, stats: Dict[str, any]):
    """创建大数定律可视化图表"""

    # 创建图表
    fig = go.Figure()

    # 添加累积均值折线
    fig.add_trace(
        go.Scatter(
            x=np.arange(1, len(cumulative_means) + 1),
            y=cumulative_means,
            mode='lines',
            name='样本均值',
            line=dict(color='#667eea', width=2)
        )
    )

    # 添加理论期望水平线
    fig.add_trace(
        go.Scatter(
            x=[1, len(cumulative_means)],
            y=[stats['theoretical_mean'], stats['theoretical_mean']],
            mode='lines',
            name='理论期望',
            line=dict(color='#ff6b6b', width=2, dash='dash')
        )
    )

    # 更新布局
    fig.update_layout(
        height=600,
        title_text=f"大数定律演示 - {stats['experiment_name']} (模拟次数={stats['num_trials']})",
        xaxis_title="实验次数",
        yaxis_title="样本均值",
        showlegend=True,
        font=dict(family="SimHei, Arial, sans-serif")
    )

    # 更新坐标轴
    fig.update_xaxes(title_text="实验次数")
    fig.update_yaxes(title_text="样本均值")

    return fig


def display_lln_statistics(stats: Dict[str, any]):
    """显示大数定律统计信息"""

    # 显示理论期望和最终均值
    st.metric("理论期望", f"{stats['theoretical_mean']:.4f}")
    st.metric("最终样本均值", f"{stats['final_mean']:.4f}")
    st.metric("绝对误差", f"{stats['absolute_error']:.4f}")
    st.metric("相对误差", f"{stats['relative_error']:.4f}")

    st.markdown("---")
    st.markdown("### 📝 结果解释")
    st.info(
        f"随着实验次数的增加，样本均值逐渐收敛到理论期望 {stats['theoretical_mean']:.4f}。"
        f"当模拟次数达到 {stats['num_trials']} 次时，"
        f"样本均值为 {stats['final_mean']:.4f}，与理论值的误差非常小。"
    )
