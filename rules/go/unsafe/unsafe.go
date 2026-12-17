package wire

import (
	"encoding/binary"
	"math"
	"unsafe"
)

// Packet codec for a sensor gateway. Some helpers were "optimised" with
// package unsafe; the safe equivalents sit next to them.

type sampleHeader struct {
	Channel uint8
	Flags   uint8
	Seq     uint32
	Stamp   int64
}

func headerSizeOnWire() uintptr {
	// ruleid: vygl.go.unsafe.unsafe
	return unsafe.Sizeof(sampleHeader{})
}

func stampOffset() uintptr {
	var h sampleHeader
	// ruleid: vygl.go.unsafe.unsafe
	return unsafe.Offsetof(h.Stamp)
}

func stampAlignment() uintptr {
	var h sampleHeader
	// ruleid: vygl.go.unsafe.unsafe
	return unsafe.Alignof(h.Stamp)
}

func reading(raw []byte) float64 {
	// ruleid: vygl.go.unsafe.unsafe
	return *(*float64)(unsafe.Pointer(&raw[0]))
}

func payloadBytes(h *sampleHeader) []byte {
	// ruleid: vygl.go.unsafe.unsafe
	return (*[16]byte)(unsafe.Pointer(h))[:]
}

func readingSafe(raw []byte) float64 {
	// ok: vygl.go.unsafe.unsafe
	return math.Float64frombits(binary.LittleEndian.Uint64(raw[:8]))
}

func encodeHeader(h sampleHeader) []byte {
	buf := make([]byte, 0, 14)
	buf = append(buf, h.Channel, h.Flags)
	buf = binary.BigEndian.AppendUint32(buf, h.Seq)
	// ok: vygl.go.unsafe.unsafe
	buf = binary.BigEndian.AppendUint64(buf, uint64(h.Stamp))
	return buf
}

func headerSizeSafe() int {
	// ok: vygl.go.unsafe.unsafe
	return binary.Size(sampleHeader{})
}

func labelBytes(label string) []byte {
	// aliases the immutable string's memory as a writable slice
	// todoruleid: vygl.go.unsafe.unsafe
	return unsafe.Slice(unsafe.StringData(label), len(label))
}

func fieldAt(base unsafe.Pointer, off uintptr) *uint32 {
	// todoruleid: vygl.go.unsafe.unsafe
	return (*uint32)(unsafe.Add(base, off))
}
