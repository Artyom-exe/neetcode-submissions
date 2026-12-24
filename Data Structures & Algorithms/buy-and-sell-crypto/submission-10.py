class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Initialisation du prix d'achat le plus bas à une valeur très grande
        # pour s'assurer que le premier prix de la liste le remplace.
        # Ou, comme vous l'avez fait avec '0' et la condition 'price_min == 0',
        # ce qui fonctionne aussi si les prix sont positifs.
        price_min = float('inf') # Ou prices[0] si la liste n'est jamais vide
        
        # Initialisation du profit maximum à 0, car le profit ne peut pas être négatif
        # (on peut choisir de ne pas acheter/vendre si ça ne rapporte rien).
        max_profit = 0

        # On parcourt chaque prix dans la liste
        for price in prices:
            # Étape 1: Mettre à jour le prix d'achat le plus bas rencontré jusqu'à présent.
            # Si le prix actuel est plus bas que notre 'price_min' enregistré,
            # alors ce 'price' devient notre nouveau 'price_min'.
            # Votre condition 'price_min == 0' gère le premier élément si price_min est initialisé à 0.
            if price < price_min: # Plus simple : price_min = min(price_min, price)
                price_min = price
            
            # Étape 2: Calculer le profit potentiel si on vendait aujourd'hui
            # avec le 'price_min' que l'on a trouvé jusqu'à présent.
            profit_today = price - price_min
            
            # Étape 3: Mettre à jour le profit maximum si le profit d'aujourd'hui est meilleur.
            if profit_today > max_profit: # Plus simple : max_profit = max(max_profit, profit_today)
                max_profit = profit_today

        # Une fois tous les prix parcourus, 'max_profit' contient le profit le plus élevé possible.
        return max_profit