import heapq
from logic.haversine import calcular_distancia

def encontrar_ruta_corta(origen, destino, datos_capitales, grafo_conexiones):
    distancias = {nodo: float('infinity') for nodo in datos_capitales}
    distancias[origen] = 0
    padres = {nodo: None for nodo in datos_capitales}
    
    pq = [(0, origen)]
    
    while pq:
        distancia_actual, nodo_actual = heapq.heappop(pq)
        
        if distancia_actual > distancias[nodo_actual]:
            continue
            
        if nodo_actual == destino:
            break
            
        for vecino in grafo_conexiones.get(nodo_actual, []):
            lat1, lon1 = datos_capitales[nodo_actual]
            lat2, lon2 = datos_capitales[vecino]
            costo = calcular_distancia(lat1, lon1, lat2, lon2)
            
            distancia_alternativa = distancia_actual + costo
            
            if distancia_alternativa < distancias[vecino]:
                distancias[vecino] = distancia_alternativa
                padres[vecino] = nodo_actual
                heapq.heappush(pq, (distancia_alternativa, vecino))
                
    ruta = []
    nodo = destino
    while nodo is not None:
        ruta.insert(0, nodo)
        nodo = padres[nodo]
        
    if len(ruta) == 1 and origen != destino:
        return [], float('infinity')
        
    return ruta, distancias[destino]
