(require '[clojure.string :as string])

(defn decompress-length [compressed]
  (loop [remaining compressed curr-length 0]
    (if (empty? remaining)
      curr-length
      (if (= \( (first remaining))
        (let [[_ len-str reps-str] (re-find #"\((\d+)x(\d+)\)" 
                                            (string/join remaining))
              len (Integer/parseInt len-str)
              reps (Integer/parseInt reps-str)]
          (recur (nthrest remaining (+ 5 len)) (+ curr-length (* len reps))))
        (recur (rest remaining) (inc curr-length))))))

(defn part1 [input] (decompress-length input))

(defn part2 [input]
  0)

(assert (= (part1 "ADVENT") 6))
(assert (= (part1 "A(1x5)BC") 7))
(assert (= (part1 "(3x3)XYZ") 9))
(assert (= (part1 "A(2x2)BCD(2x2)EFG") 11))
(assert (= (part1 "(6x1)(1x3)A") 6))
(assert (= (part1 "X(8x2)(3x3)ABCY") 18))
(println "sample good")

(def input (slurp "../inputs/day09.txt"))
(println {:silver (part1 input) :gold (part2 input)})
