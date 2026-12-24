class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # On defini les directions, la longueur et la hauteur du grid 
        # et on initialise le compteur d'îles
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0

        # On defini DFS, ce qu'il fait.
        # Il ne doit pas dépasser la longueur et la hauteur du grid
        # Il ne doit pas repasser sur une île déjà explorée 
        def dfs(r, c):
            if (r < 0 or c < 0 or c >= COLS or r >= ROWS or grid[r][c] == "0"):
                return
            
            # On explore et on marque les îles explorées par '0'
            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r + dr, c + dc)
        
        # On parcours tout le grid et on applique le DFS quand on repers un "1"
        # On ajoute + 1 à island
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1
        return islands
        
            