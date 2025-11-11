# api/crypto_endpoints.py
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from services.smart_aggregator import SmartCryptoAggregator

app = FastAPI(title="Crypto Tracker FREE API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

aggregator = SmartCryptoAggregator()

@app.get("/api/v1/cryptocurrencies")
async def get_cryptocurrencies(
    limit: int = Query(100, ge=1, le=500, description="Número de cryptos para retornar"),
    force_refresh: bool = Query(False, description="Forçar atualização dos dados")
):
    """
    Obtém lista das principais criptomoedas
    """
    try:
        data = aggregator.get_top_cryptos(limit=limit, force_refresh=force_refresh)
        
        return {
            "success": True,
            "data": data,
            "count": len(data),
            "timestamp": int(time.time())
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/cryptocurrency/{symbol}")
async def get_cryptocurrency_by_symbol(symbol: str):
    """
    Obtém dados específicos de uma criptomoeda pelo símbolo
    """
    try:
        all_cryptos = aggregator.get_top_cryptos(limit=500)
        
        # Buscar por símbolo
        crypto = next((c for c in all_cryptos if c['symbol'].upper() == symbol.upper()), None)
        
        if not crypto:
            raise HTTPException(status_code=404, detail=f"Criptomoeda {symbol} não encontrada")
        
        return {
            "success": True,
            "data": crypto
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/market/summary")
async def get_market_summary():
    """
    Resumo do mercado de criptomoedas
    """
    try:
        top_cryptos = aggregator.get_top_cryptos(limit=100)
        
        # Calcular estatísticas do mercado
        total_market_cap = sum(c.get('market_cap_usd', 0) for c in top_cryptos)
        total_volume = sum(c.get('volume_24h_usd', 0) for c in top_cryptos)
        
        # Contar cryptos em alta/baixa
        positive_24h = len([c for c in top_cryptos if c.get('percent_change_24h', 0) > 0])
        negative_24h = len([c for c in top_cryptos if c.get('percent_change_24h', 0) < 0])
        
        return {
            "success": True,
            "data": {
                "total_market_cap_usd": total_market_cap,
                "total_volume_24h_usd": total_volume,
                "cryptocurrencies_count": len(top_cryptos),
                "market_sentiment": {
                    "positive_24h": positive_24h,
                    "negative_24h": negative_24h,
                    "neutral_24h": len(top_cryptos) - positive_24h - negative_24h
                },
                "top_gainers": sorted(
                    [c for c in top_cryptos if c.get('percent_change_24h', 0) > 0],
                    key=lambda x: x.get('percent_change_24h', 0),
                    reverse=True
                )[:5],
                "top_losers": sorted(
                    [c for c in top_cryptos if c.get('percent_change_24h', 0) < 0],
                    key=lambda x: x.get('percent_change_24h', 0)
                )[:5]
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": int(time.time())}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)