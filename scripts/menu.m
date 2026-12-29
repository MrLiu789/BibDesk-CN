// Only unarchive the menu. Stand-ins have no access to BibDesk document or update logic.
#import <Cocoa/Cocoa.h>
#import <objc/runtime.h>
@interface PassiveOwner:NSObject
@end
@implementation PassiveOwner
- (void)setValue:(id)value forUndefinedKey:(NSString *)key {}
@end
static void dump(NSMenu *menu) {
    for(NSMenuItem *item in menu.itemArray) {
        if(item.title.length) printf("%s\t%s\n",item.title.UTF8String,item.keyEquivalent.UTF8String);
        if(item.submenu) dump(item.submenu);
    }
}
int main(int argc,const char **argv){
 @autoreleasepool {
    for(NSString *name in @[@"BDSKAppController",@"BDSKBookmarkController",@"BDSKDocumentController",@"BDSKPreferenceController",@"BDSKSearchBookmarkController",@"BDSKTemplateMenuController",@"SPUStandardUpdaterController"])
        objc_registerClassPair(objc_allocateClassPair(PassiveOwner.class,name.UTF8String,0));
    [NSApplication sharedApplication];
    NSBundle *b=[NSBundle bundleWithPath:[NSString stringWithUTF8String:argv[1]]];
    NSArray *objs=nil;
    if(![b loadNibNamed:@"MainMenu" owner:NSApp topLevelObjects:&objs])return 2;
    for(id o in objs)if([o isKindOfClass:NSMenu.class])dump(o);
 }
}
