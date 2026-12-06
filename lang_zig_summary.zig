// UNTESTED here (no Zig compiler). Build: zig build-exe summary.zig
// Run: ./summary data_pcsaft_numeric.csv
const std = @import("std");

pub fn main() !void {
    const allocator = std.heap.page_allocator;
    const args = try std.process.argsAlloc(allocator);
    defer std.process.argsFree(allocator, args);

    const data = try std.fs.cwd().readFileAlloc(allocator, args[1], 1 << 20);
    defer allocator.free(data);

    var lines = std.mem.splitScalar(u8, data, '\n');
    _ = lines.next(); // header
    var n: usize = 0;
    var assoc: usize = 0;
    var mw: f64 = 0;
    var eps: f64 = 0;
    while (lines.next()) |raw| {
        const line = std.mem.trimRight(u8, raw, "\r");
        if (line.len == 0) continue;
        var f = std.mem.splitScalar(u8, line, ',');
        const a = f.next().?;
        _ = f.next();
        _ = f.next();
        const e = f.next().?;
        const flag = f.next().?;
        mw += try std.fmt.parseFloat(f64, a);
        eps += try std.fmt.parseFloat(f64, e);
        if (std.mem.eql(u8, flag, "True")) assoc += 1;
        n += 1;
    }
    const nf: f64 = @floatFromInt(n);
    const out = std.io.getStdOut().writer();
    try out.print("n={d}\n", .{n});
    try out.print("mean_molarweight={d:.3}\n", .{mw / nf});
    try out.print("mean_epsilon_k={d:.3}\n", .{eps / nf});
    try out.print("association_fraction={d:.3}\n", .{@as(f64, @floatFromInt(assoc)) / nf});
}
