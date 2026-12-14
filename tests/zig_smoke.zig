const std=@import("std");
const w=@import("wrapper");
test "packed native ABI" {
    try std.testing.expectEqual(@as(i32,42),try w.add(20,22));
    try std.testing.expectEqual(@as(i32,-40),try w.add(-42,2));
    try std.testing.expectError(error.Overflow,w.add(2147483647,1));
}
