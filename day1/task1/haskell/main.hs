import GHC.Conc (disableAllocationLimit)
import GHC.IO.Handle (hGetContents)
import GHC.IO.Handle.FD (openFile)
import GHC.IO.IOMode (IOMode (ReadMode))

type ValueState = (Int, Int)

calculateValue :: ValueState -> String -> ValueState
calculateValue (location, count) input =
  let direction = take 1 input
      distance = read (drop 1 input) :: Int
   in case direction of
        "R" ->
          getValue (location, count) distance
        "L" ->
          getValue (location, count) (-distance)

getValue :: ValueState -> Int -> ValueState
getValue (current, count) distance =
  let newValue = getModuloValue (current + distance)
      wrapCount = getWrapCount (if distance > 0 then current + distance else abs (distance -current))
      newCount = count + wrapCount
  in if newValue == 0 && wrapCount == 0 then (newValue, newCount + 1) else (newValue, newCount)

getWrapCount :: Int -> Int
getWrapCount value = fromIntegral (div value 100)

getModuloValue :: Int -> Int
getModuloValue value = mod value 100

main :: IO ()
main = do
  handle <- openFile "../../input.txt" ReadMode
  contents <- hGetContents handle
  let instructions = words contents
  let (final, count) = foldl calculateValue (50, 0) instructions
  print final
  print count
