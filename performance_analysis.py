import time
import tracemalloc
import matplotlib.pyplot as plt
import numpy as np

def excutionTime (algorithmFunc,*args, **kwargs):
    start = time.time()
    algorithmFunc(*args, **kwargs)
    end = time.time()
    totalTime = end - start
    return totalTime

def visitedNodes (algorithmFunc,*args, **kwargs):
    _, visited ,_ = algorithmFunc(*args, **kwargs)
    count =0
    for i in visited:
        count += 1
    return count

def memoryUsage (algorithmFunc,*args, **kwargs):
    tracemalloc.start()
    algorithmFunc(*args,**kwargs)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    current = current/1024
    peak = peak/1024
    return current, peak

def pathCost (algorithmFunc,*args, **kwargs):
     _, _, cost = algorithmFunc(*args,**kwargs)
     totalCost = sum(cost)
     return totalCost


algorithms = []
algNames = []
execution_time = []
visited_nodes = []
currentMemory = []
peakMemory = []
path_cost = []

run = len(algorithms)

def graph ():
    for i in algorithms:
        name = i.__name__
        if 'astar' in name:
            algNames.append('AStar')
        elif 'bfs' in name:
            algNames.append('BFS')
        elif 'dfs' in name:
            algNames.append('DFS')
        elif 'greedy' in name:
            algNames.append('Greedy')
        elif 'ucs' in name:
           algNames.append('UCS')


    for i in range(run):
        execution_time.append(excutionTime(algorithms[i]))
        visited_nodes.append(visitedNodes(algorithms[i]))
        currentMemory, peakMemory.append(memoryUsage(algorithms[i]))
        path_cost.append(pathCost(algorithms[i]))

    alg = np.array(algNames)
    t = np.array(execution_time)
    v =np.array(visited_nodes)
    cur = np.array(currentMemory)
    p = np.array(peakMemory)
    cost = np.array(path_cost)

    plt.subplot(2,3,1)
    plt.xlabel('Algorithm name')  
    plt.ylabel('Executed time')
    plt.title('Executed time comparison')
    plt.bar(alg, t)

    plt.subplot(2,3,2)
    plt.xlabel('Algorithm name')
    plt.ylabel('Visited nodes')
    plt.title('Visited nodes comparison')
    plt.bar(alg, v)

    plt.subplot(2,3,3)
    plt.xlabel('Algorithm name')
    plt.ylabel('Current memory')
    plt.title('Current memory comparison')
    plt.bar(alg, cur)

    plt.subplot(2,3,4)
    plt.xlabel('Algorithm name')
    plt.ylabel('Peak memory')
    plt.title('Peak memory comparison')
    plt.bar(alg, p)

    plt.subplot(2,3,5)
    plt.xlabel('Algorithm name')
    plt.ylabel('Cost')
    plt.title('Cost comparison')
    plt.bar(alg, cost)