-- UNTESTED here (no GHC). Build: ghc Summary.hs; ./Summary data_pcsaft_numeric.csv
import System.Environment (getArgs)
import Text.Printf (printf)

splitC :: String -> [String]
splitC s = case break (== ',') s of
  (a, []) -> [a]
  (a, _:rest) -> a : splitC rest

main :: IO ()
main = do
  [path] <- getArgs
  ls <- lines <$> readFile path
  let rows = map splitC (filter (not . null) (drop 1 ls))
      n = fromIntegral (length rows) :: Double
      mw = sum [read (r !! 0) | r <- rows] / n :: Double
      eps = sum [read (r !! 3) | r <- rows] / n :: Double
      a = fromIntegral (length [r | r <- rows, r !! 4 == "True"]) / n :: Double
  printf "n=%d\n" (length rows)
  printf "mean_molarweight=%.3f\n" mw
  printf "mean_epsilon_k=%.3f\n" eps
  printf "association_fraction=%.3f\n" a
