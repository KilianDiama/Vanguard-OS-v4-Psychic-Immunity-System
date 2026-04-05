import asyncio
import logging
import time
from dataclasses import dataclass, field
from typing import Final, Protocol, List, Dict, Any, Sequence
from collections import deque
import numpy as np

# --- CONFIGURATION SYSTÈME ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | [VANGUARD_V4_ULTRA] | %(levelname)s | %(message)s'
)
logger = logging.getLogger("VanguardOS")

@dataclass(frozen=True, slots=True)
class Stimulus:
    """Unité d'information entrante immuable avec validation stricte."""
    source: str
    impact: float  # Intensité : 0.0 à 1.0
    category: str  # 'toxic', 'neutral', 'growth'
    ts: float = field(default_factory=time.monotonic)

    def __post_init__(self):
        """Validation et normalisation immédiate lors de l'instanciation."""
        # On utilise object.__setattr__ car la classe est frozen
        object.__setattr__(self, 'impact', np.clip(self.impact, 0.0, 1.0))

class ProcessingStrategy(Protocol):
    """Interface de transformation de l'énergie psychique."""
    def transform(self, impact: float, resilience: float) -> float: ...

class NeuralTransmuter:
    """Moteur de conversion non-linéaire haute fidélité."""
    def transform(self, impact: float, resilience: float) -> float:
        # Optimisation : La résilience agit comme un multiplicateur de conversion.
        # Plus on est résilient, plus l'impact "toxique" devient un carburant puissant.
        return impact * float(np.tanh(resilience * 0.15))

class MentalOS:
    """Noyau central de gestion de l'homéostasie cognitive et de l'antifragilité."""
    
    SEROTONIN_CEILING: Final[float] = 2.0
    RESILIENCE_BASE: Final[float] = 10.0
    MEMORY_DEPTH: Final[int] = 100

    def __init__(self, engine: ProcessingStrategy):
        self._serotonin = 1.0
        self._resilience = self.RESILIENCE_BASE
        self._engine = engine
        self._memory: deque = deque(maxlen=self.MEMORY_DEPTH)
        self._boot_time = time.monotonic()

    @property
    def health_report(self) -> Dict[str, Any]:
        """Télémétrie avancée de l'état interne."""
        stability = (self._serotonin / self.SEROTONIN_CEILING) * 100
        return {
            "stabilité_neuro": f"{min(100.0, stability):.2f}%",
            "index_antifragilité": round(self._resilience, 4),
            "uptime": f"{time.monotonic() - self._boot_time:.2f}s",
            "charge_mémoire": f"{len(self._memory)}/{self.MEMORY_DEPTH}",
            "statut": "OPTIMAL" if self._serotonin > 0.8 else "RESTAURATION_REQUISE"
        }

    async def pulse(self, flux: Sequence[Stimulus]) -> List[str]:
        """Traitement massif optimisé."""
        # On utilise une compréhension de liste asynchrone pour éviter les conflits d'état
        # tout en restant dans une boucle d'événement performante.
        results = []
        for signal in flux:
            results.append(await self._process_signal(signal))
        return results

    async def _process_signal(self, signal: Stimulus) -> str:
        """Logique alchimique : conversion du stress en force structurelle."""
        try:
            # 1. Analyse du signal
            impact = signal.impact
            
            # 2. Logique de Transmutation (Toxique -> Carburant)
            if signal.category == 'toxic':
                gain = self._engine.transform(impact, self._resilience)
                # Loi de l'antifragilité : ce qui ne tue pas augmente l'index
                self._resilience += (gain * 0.7)
                self._serotonin = max(0.4, self._serotonin - (impact * 0.15))
                status = "🔥 TRANSMUTÉ"
            
            # 3. Logique de Capitalisation (Growth -> Expansion)
            else:
                self._serotonin = min(self.SEROTONIN_CEILING, self._serotonin + (impact * 0.12))
                self._resilience += 0.08
                status = "✨ INTÉGRÉ"

            self._memory.append(signal)
            return f"{status} | {signal.source.upper()} | Δ_Resilience: +{self._resilience:.3f}"

        except Exception as e:
            logger.error(f"FAILSAFE : Erreur critique sur {signal.source} -> {e}")
            return "⚠️ SIGNAL_REJETÉ_POUR_INTÉGRITÉ"

# --- RUNTIME DE HAUT NIVEAU ---
async def start_vanguard():
    # Initialisation avec moteur NeuralTransmuter
    brain = MentalOS(engine=NeuralTransmuter())
    
    # Simulation d'un flux complexe
    life_flux = [
        Stimulus("Échec projet majeur", 0.9, "toxic"),
        Stimulus("Session Deep Work", 0.5, "growth"),
        Stimulus("Critique injustifiée", 0.75, "toxic"),
        Stimulus("Lecture philosophie", 0.4, "growth"),
        Stimulus("Sport intensif", 0.6, "growth")
    ]

    print("\n" + "="*50)
    print("      VANGUARD OS V4 - SYSTÈME IMMUNITAIRE PSYCHIQUE")
    print("="*50 + "\n")
    
    results = await brain.pulse(life_flux)
    
    for log in results:
        print(f" > {log}")
        await asyncio.sleep(0.05) # Simulation temps de neuro-intégration
    
    report = brain.health_report
    print(f"\n[RAPPORT FINAL]")
    for key, value in report.items():
        print(f"  • {key.replace('_', ' ').capitalize()}: {value}")
    print("\n" + "="*50)

if __name__ == "__main__":
    asyncio.run(start_vanguard())
