#include <xbox360/xbox360.h>
#define HDD "\\Device\\Harddisk0\\Partition1\\"
#define DIR HDD "Trinity37"
#define FILE37 DIR "\\"
#if USB_TEST
#define PROFILE_DIR "\\??\\game:\\"
#else
#define PROFILE_DIR FILE37
#endif

// Texto UTF-16 para la notificación del sistema. Se mantiene vivo hasta lanzar Aurora.
static void showCredit(){
    static const char16_t credit[] = u"Trinity \u00b7 Creado por W1lm3rf";
    static_assert(sizeof(char16_t) == sizeof(WCHAR), "Se requiere UTF-16");
    // Mismo tipo, usuario y prioridad que en el selector Trinity 3.9.
    XNotifyQueueUI(14, 0xff, 2, reinterpret_cast<PCWSTR>(credit), 0);
    LARGE_INTEGER delay;
    delay.QuadPart = -2000LL * 10000; // Tiempo relativo en unidades de 100 ns.
    KeDelayExecutionThread(KernelMode, 0, &delay);
}

#if ACTIVE
extern "C" unsigned callDL(void*, const char*, unsigned*);
static const char* const paths[]={HDD "xbdm.xex", HDD "xbGuard.xex", HDD "JRPC2.xex", HDD "RPC.xex"};
static const unsigned char expected[]={
#include "profile.inc"
};

#endif
static OBJECT_ATTRIBUTES attrs(STRING& name, const char* path){
    RtlInitAnsiString(&name,path);
    OBJECT_ATTRIBUTES a={0,&name,OBJ_CASE_INSENSITIVE};
    return a;
}
static bool exists(const char* path){
    STRING name;
    OBJECT_ATTRIBUTES a=attrs(name,path);
    FILE_NETWORK_OPEN_INFORMATION info;
    return NtQueryFullAttributesFile(&a,&info)==0 && !(info.FileAttributes&FILE_ATTRIBUTE_DIRECTORY);
}
#if ACTIVE
static bool profile(){
    STRING name;
    OBJECT_ATTRIBUTES a=attrs(name,PROFILE_DIR "A.ini");
    IO_STATUS_BLOCK io={};
    HANDLE f;
    if(NtOpenFile(&f,GENERIC_READ|SYNCHRONIZE,&a,&io,FILE_SHARE_READ,
        FILE_NON_DIRECTORY_FILE|FILE_SYNCHRONOUS_IO_NONALERT)!=0) return false;
    unsigned char data[1024];
    NTSTATUS s=NtReadFile(f,0,0,0,&io,data,sizeof data,0);
    NtClose(f);
    if(s!=0 || io.Information>=sizeof data) return false;
    unsigned n=0;
    for(unsigned i=0;i<io.Information;i++){
        if(data[i]=='\r' && i+1<io.Information && data[i+1]=='\n') continue;
        if(n>=sizeof expected || data[i]!=expected[n++]) return false;
    }
    return n==sizeof expected;
}
static void logResult(const char *message){
    STRING name;
    OBJECT_ATTRIBUTES a=attrs(name,PROFILE_DIR "PerfilA.log");
    IO_STATUS_BLOCK io={};
    HANDLE f;
    if(NtCreateFile(&f,GENERIC_WRITE|SYNCHRONIZE,&a,&io,0,FILE_ATTRIBUTE_NORMAL,
        FILE_SHARE_READ,FILE_OVERWRITE_IF,FILE_SYNCHRONOUS_IO_NONALERT|FILE_NON_DIRECTORY_FILE)!=0) return;
    unsigned len=0;
    while(message[len]) ++len;
    NtWriteFile(f,0,0,0,&io,(void*)message,len,0);
    NtClose(f);
}
static bool run(){
    if(!profile()){logResult("ERROR A.ini");return false;}
    PLDR_DATA_TABLE_ENTRY mod=0;
    void *start=0,*set=0;
    if(XexGetModuleHandle("launch.xex",&mod)!=0 || !mod ||
       XexGetProcedureAddress(mod,2,&start)!=0 || !start ||
       XexGetProcedureAddress(mod,10,&set)!=0 || !set){
        logResult("ERROR DashLaunch");return false;
    }
    for(unsigned i=0;i<4;i++){
        if(!exists(paths[i])){logResult(paths[i]);return false;}
        PLDR_DATA_TABLE_ENTRY loaded=0;
        const char* base=paths[i]+sizeof(HDD)-1;
        if(XexGetModuleHandle(base,&loaded)==0 && loaded){
            logResult("ERROR modulo ya presente. Apagar por completo.");return false;
        }
    }
    for(unsigned i=0;i<4;i++){
        logResult(paths[i]);
        if(callDL(start,paths[i],0)!=0) return false;
    }
    // Verify residency separately from the loader's return status.
    for(unsigned i=0;i<4;i++){
        PLDR_DATA_TABLE_ENTRY loaded=0;
        const char* base=paths[i]+sizeof(HDD)-1;
        if(XexGetModuleHandle(base,&loaded)!=0 || !loaded){
            logResult(base);
            return false;
        }
    }
    unsigned off=0;
    logResult("ERROR liveblock");
    if(!callDL(set,"liveblock",&off)) return false;
    logResult("ACTIVO OK: 4 modulos presentes antes de Aurora");
    return true;
}
#endif

extern "C" int main(int,char**){
    STRING link,target;
    RtlInitAnsiString(&link,"\\??\\tr40:");
    RtlInitAnsiString(&target,DIR);
    if(!exists(FILE37 "Aurora.xex") || ObCreateSymbolicLink(&link,&target)!=0 ||
       !exists("\\??\\tr40:\\Aurora.xex")){
#if ACTIVE
        logResult("ERROR Aurora o enlace tr40");
#endif
        XamLoaderLaunchTitle("flash:\\dash.xex",0);
    }
#if ACTIVE
    logResult("Inicio A");
    if(!run()) XamLoaderLaunchTitle("flash:\\dash.xex",0);
#endif
    showCredit();
    XamLoaderLaunchTitle("tr40:\\Aurora.xex",0);
}
