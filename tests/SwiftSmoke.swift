@main
struct Smoke {
    static func main() throws {
        let n = try add(-42,2)
        precondition(n == -40)
        do {
            _ = try add(Int32.max,1)
            fatalError("overflow accepted")
        } catch WrapperError.overflow {
            print("Swift ABI smoke passed")
        }
    }
}
