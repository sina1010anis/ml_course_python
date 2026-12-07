package main

import (
	"fmt"
)

func main() {

	MyAvg(0)

}

func MyAvg(n int) {

	if n < 10 {
		n += 1
		MyAvg(n)
	}

	fmt.Println("Hello")
	// time.Sleep(time.Second)

}
