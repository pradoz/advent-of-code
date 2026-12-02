package main

import (
	"bufio"
	"container/heap"
	"fmt"
	"log"
	"os"
	"strconv"
)

type Item struct {
	key       uint
	frequency uint
}

// :sob:
type MinPrioQueue []*Item
func (pq MinPrioQueue) Len() int { return len(pq) }
func (pq MinPrioQueue) Less(i, j int) bool {
	return pq[i].frequency < pq[j].frequency
}
func (pq MinPrioQueue) Swap(i, j int) {
	tmp := pq[i]
	pq[i] = pq[j]
	pq[j] = tmp
}
func (pq *MinPrioQueue) Push(x any) {
	item := x.(*Item)
	*pq = append(*pq, item)
}
func (pq *MinPrioQueue) Pop() any {
	old := *pq
	n := len(old)
	item := old[n-1]
	old[n-1] = nil
	*pq = old[0 : n-1]
	return item
}

type MaxPrioQueue []*Item
func (pq MaxPrioQueue) Len() int { return len(pq) }
func (pq MaxPrioQueue) Less(i, j int) bool {
	return pq[i].frequency > pq[j].frequency
}
func (pq MaxPrioQueue) Swap(i, j int) {
	tmp := pq[i]
	pq[i] = pq[j]
	pq[j] = tmp
}
func (pq *MaxPrioQueue) Push(x any) {
	item := x.(*Item)
	*pq = append(*pq, item)
}
func (pq *MaxPrioQueue) Pop() any {
	old := *pq
	n := len(old)
	item := old[n-1]
	old[n-1] = nil
	*pq = old[0 : n-1]
	return item
}

func read(file *os.File) []uint {
	data := []uint{}
	scanner := bufio.NewScanner(file)

	for scanner.Scan() {
		line := scanner.Text()
		x, err := strconv.ParseUint(line, 10, strconv.IntSize)
		if err != nil {
			log.Fatal("failed str to uint conversion")
		}
		data = append(data, uint(x))
	}
	if scanner.Err() != nil {
		log.Fatal("scanner hit an error")
	}
	return data
}

func to_freq(data []uint) map[uint]uint {
	freq := map[uint]uint{}
	for _, d := range data {
		freq[d]++
	}
	return freq
}

func build_prio_queue(freq map[uint]uint, q heap.Interface, k int) {
	i := 0
	for key, val := range freq {
		item := &Item{key, val}
		heap.Push(q, item)
		i++

		if i > k {
			heap.Pop(q)
		}

	}
}

func part1(data []uint) uint {
	freq := to_freq(data)
	q := MinPrioQueue{}
	build_prio_queue(freq, &q, 3)
	var result uint = 1

	for q.Len() > 0 {
		entry := heap.Pop(&q).(*Item)
		result *= entry.key
	}
	return result
}

func part2(data []uint) uint {
	freq := to_freq(data)
	q := MaxPrioQueue{}
	build_prio_queue(freq, &q, 3)
	var result uint = 1

	for q.Len() > 0 {
		entry := heap.Pop(&q).(*Item)
		result *= entry.key
	}
	return result
}

func main() {
	fname := "sample.txt"
	// fname = "input.txt" // gitignored
	file, err := os.Open("2026/day1/" + fname)
	if err != nil {
		log.Fatalf("failed to open file %s", fname)
	}
	defer file.Close()
	data := read(file)

	part1Result := part1(data)
	part2Result := part2(data)

	const part1Expected uint = 186276
	const part2Expected uint = 193050
	if fname == "sample.txt" && (part1Result != part1Expected || part2Result != part2Expected) {
		fmt.Fprintln(os.Stderr, "Sample results do not match expected values")
		os.Exit(1)
	}

	fmt.Printf("Part 1: %d\n", part1Result)
	fmt.Printf("Part 2: %d\n", part2Result)
}
