import networkx as nx
import time

def main():
    file_path = 'facebook_combined.txt'
    
    # 1. 測量讀檔與建圖時間
    start_time = time.time()
    G = nx.read_edgelist(file_path, create_using=nx.Graph(), nodetype=int)
    build_time = time.time() - start_time
    
    V = G.number_of_nodes()
    E = G.number_of_edges()
    avg_degree = sum(dict(G.degree()).values()) / V
    
    print(f"節點數 |V|: {V}")
    print(f"邊數 |E|: {E}")
    print(f"平均 Degree: {avg_degree:.2f}")
    print(f"建圖時間: {build_time:.4f} 秒\n")
    
    # 選擇一個起始節點 (例如檔案中的節點 0)
    start_node = 0
    
    # 2. 測量 BFS 時間
    start_bfs = time.time()
    bfs_edges = list(nx.bfs_edges(G, source=start_node))
    bfs_time = time.time() - start_bfs
    print(f"BFS 執行時間: {bfs_time:.6f} 秒")
    
    # 3. 測量 DFS 時間
    start_dfs = time.time()
    dfs_edges = list(nx.dfs_edges(G, source=start_node))
    dfs_time = time.time() - start_dfs
    print(f"DFS 執行時間: {dfs_time:.6f} 秒")
    
    print(f"BFS 與 DFS 時間差: {abs(bfs_time - dfs_time):.6f} 秒")

if __name__ == "__main__":
    main()