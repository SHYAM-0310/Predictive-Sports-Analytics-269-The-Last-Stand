import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import { AppState, MatchState, WinProbabilityData, MomentumData, PartnershipData, TargetSimulation, PlayerAnalysis } from '../types';

interface AppStore extends AppState {
  // Actions
  setMatchState: (matchState: Partial<MatchState>) => void;
  setWinProbability: (data: WinProbabilityData | null) => void;
  setMomentum: (data: MomentumData | null) => void;
  setPartnership: (data: PartnershipData | null) => void;
  setTargetSimulation: (data: TargetSimulation | null) => void;
  setPlayerAnalysis: (data: PlayerAnalysis | null) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
  toggleDarkMode: () => void;
  resetPredictions: () => void;
}

const initialMatchState: MatchState = {
  currentScore: 0,
  wicketsLost: 0,
  oversCompleted: 0,
  inningsType: 'first',
  battingTeam: 'Team A',
  bowlingTeam: 'Team B',
  matchPhase: 'powerplay'
};

export const useAppStore = create<AppStore>()(
  devtools(
    persist(
      (set, get) => ({
        // Initial state
        matchState: initialMatchState,
        winProbability: null,
        momentum: null,
        partnership: null,
        targetSimulation: null,
        playerAnalysis: null,
        isLoading: false,
        error: null,
        darkMode: false,

        // Actions
        setMatchState: (newMatchState) =>
          set((state) => ({
            matchState: { ...state.matchState, ...newMatchState }
          }), false, 'setMatchState'),

        setWinProbability: (data) =>
          set({ winProbability: data }, false, 'setWinProbability'),

        setMomentum: (data) =>
          set({ momentum: data }, false, 'setMomentum'),

        setPartnership: (data) =>
          set({ partnership: data }, false, 'setPartnership'),

        setTargetSimulation: (data) =>
          set({ targetSimulation: data }, false, 'setTargetSimulation'),

        setPlayerAnalysis: (data) =>
          set({ playerAnalysis: data }, false, 'setPlayerAnalysis'),

        setLoading: (loading) =>
          set({ isLoading: loading }, false, 'setLoading'),

        setError: (error) =>
          set({ error }, false, 'setError'),

        toggleDarkMode: () =>
          set((state) => ({ darkMode: !state.darkMode }), false, 'toggleDarkMode'),

        resetPredictions: () =>
          set({
            winProbability: null,
            momentum: null,
            partnership: null,
            targetSimulation: null,
            playerAnalysis: null,
            error: null
          }, false, 'resetPredictions'),
      }),
      {
        name: 'cricket-sense-store',
        partialize: (state) => ({
          matchState: state.matchState,
          darkMode: state.darkMode
        })
      }
    ),
    { name: 'CricketSense Store' }
  )
);

// Selectors for better performance
export const useMatchState = () => useAppStore((state) => state.matchState);
export const useWinProbability = () => useAppStore((state) => state.winProbability);
export const useMomentum = () => useAppStore((state) => state.momentum);
export const usePartnership = () => useAppStore((state) => state.partnership);
export const useTargetSimulation = () => useAppStore((state) => state.targetSimulation);
export const usePlayerAnalysis = () => useAppStore((state) => state.playerAnalysis);
export const useLoading = () => useAppStore((state) => state.isLoading);
export const useError = () => useAppStore((state) => state.error);
export const useDarkMode = () => useAppStore((state) => state.darkMode);