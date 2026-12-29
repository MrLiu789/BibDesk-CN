#import <Cocoa/Cocoa.h>
int main(int argc,const char **argv) {
 @autoreleasepool {
    NSBundle *b=[NSBundle bundleWithPath:[NSString stringWithUTF8String:argv[1]]];
    if(!b)return 2; NSLog(@"%@ %@ %@",NSLocale.preferredLanguages,b.localizations, NSBundle.mainBundle.preferredLocalizations);
    NSLog(@"%@ %@ %@ %@",b.preferredLocalizations,[b localizedStringForKey:@"58.title" value:@"?" table:@"MainMenu"],[b localizedStringForKey:@"New" value:@"?" table:nil],[b localizedStringForKey:@"Cite Key" value:@"?" table:@"BibTeXKeys"]);
    NSString *lang=[NSString stringWithUTF8String:argv[2]];
    NSString *dir=[[b resourcePath] stringByAppendingPathComponent:[lang stringByAppendingPathExtension:@"lproj"]];
    int n=0;
    for (NSString *file in [[NSFileManager defaultManager] contentsOfDirectoryAtPath:dir error:nil]){
      if(![file.pathExtension isEqual:@"strings"]) continue;
      NSDictionary *table=[NSDictionary dictionaryWithContentsOfFile:[dir stringByAppendingPathComponent:file]];
      if(!table)return 3;
      for(NSString *key in table){
         NSString *v=[b localizedStringForKey:key value:@"?" table:file.stringByDeletingPathExtension];
         if (![v isEqual:table[key]]){NSLog(@"Mismatch %@ %@ %@ %@",file,key,v,table[key]);return 4;}
         n++;
      }
    }
    NSLog(@"%d matched",n);
    if(n<2162)return 5;
    if(argc>3 && !strcmp(argv[3],"measure")){
      char *line=NULL;size_t cap=0;
      while(getline(&line,&cap,stdin)>0){
        NSString *s=[[NSString stringWithUTF8String:line] stringByTrimmingCharactersInSet:NSCharacterSet.newlineCharacterSet];
        printf("%.1f\n",[s sizeWithAttributes:@{NSFontAttributeName:[NSFont systemFontOfSize:13]}].width);
      }
    }
 }
 return 0;
}
