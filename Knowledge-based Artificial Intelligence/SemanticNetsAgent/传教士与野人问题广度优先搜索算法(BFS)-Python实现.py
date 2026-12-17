# -*- coding: utf-8 -*-
"""
Created on Sun Jan 24 09:16:54 2021

@author: zhaoz
"""

import time
# global n, num, start, q, actions, path, checklist, graph

n = 0  # 人数，因为要用到别的函数里，直接作为全局变量
num = 0  # 路径的个数
start = 0
q = []  # 作为队列
actions = []  # 动作，即变化的方式，表示方式[M, C]（传教士、野人）
path = []  # 路径
checkList = []  # 已经遍历过的点
graph = {}  # 图


def judge(state_b, state):
    # 判断是否都不小于0
    if state[0] < 0 or state[1] < 0 or state[2] < 0 or state[3] < 0:
        return False

    # 判断是否都满足不被吃的条件
    if (state[0] < state[1] and state[0] != 0) or (state[2] < state[3] and state[2] != 0):
        return False

    # 满足上述条件为有效点，加入到图中
    if tuple(state_b) in graph.keys():
        graph[tuple(state_b)].append(tuple(state))
    else:
        graph[tuple(state_b)] = [tuple(state)]

    # 已经遍历过，不需要继续遍历
    if state in checkList:
        return False

    return True


def handler():
    global num, start

    # 队列非空
    while len(q) > 0:
        # 出队
        state_b = q.pop(0)
        checkList.append(state_b)
        # 到达目标状态
        if state_b[0] == 0 and state_b[1] == 0:
            end = time.perf_counter() - start
            print(end)
            continue

        # 执行动作
        state_n = [0]*5
        for action in actions:
            state_n[0] = state_b[0] - action[0] * state_b[4]
            state_n[1] = state_b[1] - action[1] * state_b[4]
            state_n[2] = state_b[2] + action[0] * state_b[4]
            state_n[3] = state_b[3] + action[1] * state_b[4]
            state_n[4] = -state_b[4]
            temp = state_n[:]

            # 判断是否符合条件
            if judge(state_b, temp):
                # 入队
                if temp not in q:
                    q.append(temp)


def show(state):
    global n, num

    # 判断是否走过重复的点
    if state in path:
        # 加入列表，因为递归结束后会弹出
        path.append(state)
        return

    # 到达目标状态
    if state == (0, 0, n, n, -1):
        path.append(state)
        num += 1
        print("第%d条路径：" % num)

        # 显示路径
        str1 = "{:^6}{:^6}{:^6}{:^6}{:^6}"
        print(str1.format("ML", "CL", "MR", "CR", "B"))
        for i in path:
            print(str1.format(i[0], i[1], i[2], i[3], i[4]))
        return

    # 符合条件，加入路径
    path.append(state)

    # 寻找该点的子节点
    for i in range(len(graph[state])):
        show(graph[state][i])
        path.pop()


def main():
    global n, start

    # 输入
    n = int(input("输入人数N："))
    k = int(input("输入载客量K："))

    # 初始状态
    state = [n, n, 0, 0, 1]
    q.append(state)

    # 生成动作
    # i：移动传教士和野人之和，从1到k
    for i in range(1, k + 1):
        # j：传教士的数目，从0到i
        for j in range(i + 1):
            # 如果满足传教士不少于野人或传教士为0，动作有效
            if (j >= i - j) or (j == 0):
                actions.append([j, i - j])
    # 生成完毕

    # 非递归
    start = time.perf_counter()
    handler()

    # 递归显示路径
    show((n, n, 0, 0, 1))
    print("总共有%d条路径" % num)


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(e)