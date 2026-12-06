// UNTESTED here (no Objective-C compiler). Build: clang -framework Foundation summary.m -o summary
#import <Foundation/Foundation.h>

int main(int argc, const char *argv[]) {
    @autoreleasepool {
        NSString *text = [NSString stringWithContentsOfFile:@(argv[1]) encoding:NSUTF8StringEncoding error:nil];
        NSArray *lines = [text componentsSeparatedByString:@"\n"];
        double mw = 0, eps = 0; NSInteger n = 0, assoc = 0;
        for (NSUInteger i = 1; i < lines.count; i++) {
            NSString *l = lines[i];
            if (l.length == 0) continue;
            NSArray *f = [l componentsSeparatedByString:@","];
            mw += [f[0] doubleValue]; eps += [f[3] doubleValue];
            if ([f[4] isEqualToString:@"True"]) assoc++;
            n++;
        }
        printf("n=%ld\n", (long)n);
        printf("mean_molarweight=%.3f\n", mw / n);
        printf("mean_epsilon_k=%.3f\n", eps / n);
        printf("association_fraction=%.3f\n", (double)assoc / n);
    }
    return 0;
}
