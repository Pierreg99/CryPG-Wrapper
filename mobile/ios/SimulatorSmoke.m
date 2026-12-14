/* Disposable CI-only simulator app, no networking or device permissions. */
#import <UIKit/UIKit.h>
#include "crypg_wrapper.h"
@interface SmokeDelegate : UIResponder <UIApplicationDelegate>
@property(nonatomic,strong) UIWindow *window;
@end
@implementation SmokeDelegate
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)options {
    (void)application; (void)options;
    crypg_add_result a=crypg_add(20,22), b=crypg_add(INT32_MAX,1);
    BOOL ok=crypg_abi_version()==1 && a.status==0 && a.value==42 && b.status==1
        && crypg_add_packed(-42,2)==(int64_t)(uint32_t)(-40);
    NSString *status=ok?@"PASS":@"FAIL";
    NSString *path=[NSHomeDirectory() stringByAppendingPathComponent:@"Documents/crypg-smoke.txt"];
    [[NSFileManager defaultManager] createDirectoryAtPath:[path stringByDeletingLastPathComponent] withIntermediateDirectories:YES attributes:nil error:nil];
    if(![status writeToFile:path atomically:YES encoding:NSUTF8StringEncoding error:nil])abort();
    self.window=[[UIWindow alloc] initWithFrame:UIScreen.mainScreen.bounds];
    UIViewController *vc=[UIViewController new];vc.view.backgroundColor=UIColor.whiteColor;
    self.window.rootViewController=vc;[self.window makeKeyAndVisible];
    return YES;
}
@end
int main(int argc,char **argv){@autoreleasepool{return UIApplicationMain(argc,argv,nil,NSStringFromClass([SmokeDelegate class]));}}
