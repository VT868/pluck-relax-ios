#!/usr/bin/env python3
"""Sinh PluckRelax.xcodeproj (định dạng Xcode 16+, thư mục đồng bộ) không cần XcodeGen."""
import hashlib, os, plistlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "PluckRelax"
BUNDLE_ID = "app.pluckrelax.game"
TEAM = "4WH9J6BBF4"
VERSION = "1.0.0"
BUILD = open(os.path.join(ROOT, "ci", "build-number")).read().strip()

def oid(name):
    return hashlib.md5(("pluckrelax:" + name).encode()).hexdigest()[:24].upper()

I = {k: oid(k) for k in ["proj", "main", "products", "pApp", "gApp", "exApp", "tApp", "sApp", "fApp", "rApp",
                         "clProj", "clApp", "pDebug", "pRelease", "aDebug", "aRelease"]}

def q(v):
    s = str(v)
    if s and all(c.isalnum() or c in "._/" for c in s):
        return s
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

def settings(d):
    out = []
    for k in sorted(d):
        v = d[k]
        if isinstance(v, list):
            out.append(f"\t\t\t\t{k} = (\n" + "".join(f"\t\t\t\t\t{q(x)},\n" for x in v) + "\t\t\t\t);")
        else:
            out.append(f"\t\t\t\t{k} = {q(v)};")
    return "\n".join(out)

common = {
    "ALWAYS_SEARCH_USER_PATHS": "NO", "CLANG_ENABLE_MODULES": "YES", "CLANG_ENABLE_OBJC_ARC": "YES",
    "COPY_PHASE_STRIP": "NO", "ENABLE_STRICT_OBJC_MSGSEND": "YES", "ENABLE_USER_SCRIPT_SANDBOXING": "YES",
    "GCC_C_LANGUAGE_STANDARD": "gnu17", "IPHONEOS_DEPLOYMENT_TARGET": "16.0", "SDKROOT": "iphoneos",
    "SWIFT_VERSION": "5.0", "MTL_FAST_MATH": "YES", "LOCALIZATION_PREFERS_STRING_CATALOGS": "NO",
    "SWIFT_EMIT_LOC_STRINGS": "NO",
}
proj_debug = dict(common, **{"DEBUG_INFORMATION_FORMAT": "dwarf", "ENABLE_TESTABILITY": "YES", "GCC_OPTIMIZATION_LEVEL": "0",
    "ONLY_ACTIVE_ARCH": "YES", "SWIFT_ACTIVE_COMPILATION_CONDITIONS": "DEBUG $(inherited)", "SWIFT_OPTIMIZATION_LEVEL": "-Onone",
    "GCC_PREPROCESSOR_DEFINITIONS": ["DEBUG=1", "$(inherited)"], "MTL_ENABLE_DEBUG_INFO": "INCLUDE_SOURCE"})
proj_release = dict(common, **{"DEBUG_INFORMATION_FORMAT": "dwarf-with-dsym", "ENABLE_NS_ASSERTIONS": "NO",
    "SWIFT_COMPILATION_MODE": "wholemodule", "VALIDATE_PRODUCT": "YES", "MTL_ENABLE_DEBUG_INFO": "NO"})
app = {"CODE_SIGN_STYLE": "Automatic", "DEVELOPMENT_TEAM": TEAM, "MARKETING_VERSION": VERSION,
    "CURRENT_PROJECT_VERSION": BUILD, "TARGETED_DEVICE_FAMILY": "1,2", "GENERATE_INFOPLIST_FILE": "NO",
    "SUPPORTED_PLATFORMS": "iphoneos iphonesimulator", "SUPPORTS_MACCATALYST": "NO",
    "SUPPORTS_MAC_DESIGNED_FOR_IPHONE_IPAD": "NO", "SUPPORTS_XR_DESIGNED_FOR_IPHONE_IPAD": "NO",
    "PRODUCT_NAME": "$(TARGET_NAME)", "SWIFT_EMIT_LOC_STRINGS": "NO",
    "PRODUCT_BUNDLE_IDENTIFIER": BUNDLE_ID, "INFOPLIST_FILE": "Game/Info.plist",
    "ASSETCATALOG_COMPILER_APPICON_NAME": "AppIcon",
    "LD_RUNPATH_SEARCH_PATHS": ["$(inherited)", "@executable_path/Frameworks"]}

def cfg(key, name, d):
    return f"\t\t{I[key]} /* {name} */ = {{\n\t\t\tisa = XCBuildConfiguration;\n\t\t\tbuildSettings = {{\n{settings(d)}\n\t\t\t}};\n\t\t\tname = {name};\n\t\t}};\n"

def phase(key, isa, name):
    return f"\t\t{I[key]} /* {name} */ = {{\n\t\t\tisa = {isa};\n\t\t\tbuildActionMask = 2147483647;\n\t\t\tfiles = (\n\t\t\t);\n\t\t\trunOnlyForDeploymentPostprocessing = 0;\n\t\t}};\n"

p = []
p.append("// !$*UTF8*$!\n{\n\tarchiveVersion = 1;\n\tclasses = {\n\t};\n\tobjectVersion = 77;\n\tobjects = {\n\n")
p.append("/* Begin PBXFileReference section */\n")
p.append(f"\t\t{I['pApp']} /* {NAME}.app */ = {{isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = {NAME}.app; sourceTree = BUILT_PRODUCTS_DIR; }};\n")
p.append("/* End PBXFileReference section */\n\n/* Begin PBXFileSystemSynchronizedBuildFileExceptionSet section */\n")
p.append(f"\t\t{I['exApp']} /* Exceptions for \"Game\" folder in \"{NAME}\" target */ = {{\n\t\t\tisa = PBXFileSystemSynchronizedBuildFileExceptionSet;\n\t\t\tmembershipExceptions = (\n\t\t\t\tInfo.plist,\n\t\t\t);\n\t\t\ttarget = {I['tApp']} /* {NAME} */;\n\t\t}};\n")
p.append("/* End PBXFileSystemSynchronizedBuildFileExceptionSet section */\n\n/* Begin PBXFileSystemSynchronizedRootGroup section */\n")
p.append(f"\t\t{I['gApp']} /* Game */ = {{\n\t\t\tisa = PBXFileSystemSynchronizedRootGroup;\n\t\t\texceptions = (\n\t\t\t\t{I['exApp']} /* Exceptions for \"Game\" folder in \"{NAME}\" target */,\n\t\t\t);\n\t\t\tpath = Game;\n\t\t\tsourceTree = \"<group>\";\n\t\t}};\n")
p.append("/* End PBXFileSystemSynchronizedRootGroup section */\n\n/* Begin PBXFrameworksBuildPhase section */\n")
p.append(phase("fApp", "PBXFrameworksBuildPhase", "Frameworks"))
p.append("/* End PBXFrameworksBuildPhase section */\n\n/* Begin PBXGroup section */\n")
p.append(f"\t\t{I['main']} = {{\n\t\t\tisa = PBXGroup;\n\t\t\tchildren = (\n\t\t\t\t{I['gApp']} /* Game */,\n\t\t\t\t{I['products']} /* Products */,\n\t\t\t);\n\t\t\tsourceTree = \"<group>\";\n\t\t}};\n")
p.append(f"\t\t{I['products']} /* Products */ = {{\n\t\t\tisa = PBXGroup;\n\t\t\tchildren = (\n\t\t\t\t{I['pApp']} /* {NAME}.app */,\n\t\t\t);\n\t\t\tname = Products;\n\t\t\tsourceTree = \"<group>\";\n\t\t}};\n")
p.append("/* End PBXGroup section */\n\n/* Begin PBXNativeTarget section */\n")
p.append(f"\t\t{I['tApp']} /* {NAME} */ = {{\n\t\t\tisa = PBXNativeTarget;\n\t\t\tbuildConfigurationList = {I['clApp']} /* Build configuration list for PBXNativeTarget \"{NAME}\" */;\n\t\t\tbuildPhases = (\n\t\t\t\t{I['sApp']} /* Sources */,\n\t\t\t\t{I['fApp']} /* Frameworks */,\n\t\t\t\t{I['rApp']} /* Resources */,\n\t\t\t);\n\t\t\tbuildRules = (\n\t\t\t);\n\t\t\tdependencies = (\n\t\t\t);\n\t\t\tfileSystemSynchronizedGroups = (\n\t\t\t\t{I['gApp']} /* Game */,\n\t\t\t);\n\t\t\tname = {NAME};\n\t\t\tpackageProductDependencies = (\n\t\t\t);\n\t\t\tproductName = {NAME};\n\t\t\tproductReference = {I['pApp']} /* {NAME}.app */;\n\t\t\tproductType = \"com.apple.product-type.application\";\n\t\t}};\n")
p.append("/* End PBXNativeTarget section */\n\n/* Begin PBXProject section */\n")
p.append(f"\t\t{I['proj']} /* Project object */ = {{\n\t\t\tisa = PBXProject;\n\t\t\tattributes = {{\n\t\t\t\tBuildIndependentTargetsInParallel = 1;\n\t\t\t\tLastSwiftUpdateCheck = 2600;\n\t\t\t\tLastUpgradeCheck = 2600;\n\t\t\t\tTargetAttributes = {{\n\t\t\t\t\t{I['tApp']} = {{\n\t\t\t\t\t\tCreatedOnToolsVersion = 26.0;\n\t\t\t\t\t}};\n\t\t\t\t}};\n\t\t\t}};\n\t\t\tbuildConfigurationList = {I['clProj']} /* Build configuration list for PBXProject \"{NAME}\" */;\n\t\t\tdevelopmentRegion = en;\n\t\t\thasScannedForEncodings = 0;\n\t\t\tknownRegions = (\n\t\t\t\ten,\n\t\t\t\tBase,\n\t\t\t\tvi,\n\t\t\t);\n\t\t\tmainGroup = {I['main']};\n\t\t\tminimizedProjectReferenceProxies = 1;\n\t\t\tpreferredProjectObjectVersion = 77;\n\t\t\tproductRefGroup = {I['products']} /* Products */;\n\t\t\tprojectDirPath = \"\";\n\t\t\tprojectRoot = \"\";\n\t\t\ttargets = (\n\t\t\t\t{I['tApp']} /* {NAME} */,\n\t\t\t);\n\t\t}};\n")
p.append("/* End PBXProject section */\n\n/* Begin PBXResourcesBuildPhase section */\n")
p.append(phase("rApp", "PBXResourcesBuildPhase", "Resources"))
p.append("/* End PBXResourcesBuildPhase section */\n\n/* Begin PBXSourcesBuildPhase section */\n")
p.append(phase("sApp", "PBXSourcesBuildPhase", "Sources"))
p.append("/* End PBXSourcesBuildPhase section */\n\n/* Begin XCBuildConfiguration section */\n")
p.append(cfg("pDebug", "Debug", proj_debug)); p.append(cfg("pRelease", "Release", proj_release))
p.append(cfg("aDebug", "Debug", app)); p.append(cfg("aRelease", "Release", app))
p.append("/* End XCBuildConfiguration section */\n\n/* Begin XCConfigurationList section */\n")
for cl, dbg, rel, label in [("clProj", "pDebug", "pRelease", f'PBXProject "{NAME}"'), ("clApp", "aDebug", "aRelease", f'PBXNativeTarget "{NAME}"')]:
    p.append(f"\t\t{I[cl]} /* Build configuration list for {label} */ = {{\n\t\t\tisa = XCConfigurationList;\n\t\t\tbuildConfigurations = (\n\t\t\t\t{I[dbg]} /* Debug */,\n\t\t\t\t{I[rel]} /* Release */,\n\t\t\t);\n\t\t\tdefaultConfigurationIsVisible = 0;\n\t\t\tdefaultConfigurationName = Release;\n\t\t}};\n")
p.append("/* End XCConfigurationList section */\n\t};\n\trootObject = " + I['proj'] + " /* Project object */;\n}\n")

os.makedirs(os.path.join(ROOT, f"{NAME}.xcodeproj"), exist_ok=True)
open(os.path.join(ROOT, f"{NAME}.xcodeproj", "project.pbxproj"), "w").write("".join(p))

sdir = os.path.join(ROOT, f"{NAME}.xcodeproj", "xcshareddata", "xcschemes")
os.makedirs(sdir, exist_ok=True)
ref = f'<BuildableReference BuildableIdentifier = "primary" BlueprintIdentifier = "{I["tApp"]}" BuildableName = "{NAME}.app" BlueprintName = "{NAME}" ReferencedContainer = "container:{NAME}.xcodeproj"></BuildableReference>'
scheme = f"""<?xml version="1.0" encoding="UTF-8"?>
<Scheme LastUpgradeVersion = "2600" version = "1.7">
   <BuildAction parallelizeBuildables = "YES" buildImplicitDependencies = "YES">
      <BuildActionEntries>
         <BuildActionEntry buildForTesting = "YES" buildForRunning = "YES" buildForProfiling = "YES" buildForArchiving = "YES" buildForAnalyzing = "YES">
            {ref}
         </BuildActionEntry>
      </BuildActionEntries>
   </BuildAction>
   <TestAction buildConfiguration = "Debug" selectedDebuggerIdentifier = "Xcode.DebuggerFoundation.Debugger.LLDB" selectedLauncherIdentifier = "Xcode.DebuggerFoundation.Launcher.LLDB" shouldUseLaunchSchemeArgsEnv = "YES"></TestAction>
   <LaunchAction buildConfiguration = "Debug" selectedDebuggerIdentifier = "Xcode.DebuggerFoundation.Debugger.LLDB" selectedLauncherIdentifier = "Xcode.DebuggerFoundation.Launcher.LLDB" launchStyle = "0" useCustomWorkingDirectory = "NO" ignoresPersistentStateOnLaunch = "NO" debugDocumentVersioning = "YES" debugServiceExtension = "internal" allowLocationSimulation = "YES">
      <BuildableProductRunnable runnableDebuggingMode = "0">
         {ref}
      </BuildableProductRunnable>
   </LaunchAction>
   <ProfileAction buildConfiguration = "Release" shouldUseLaunchSchemeArgsEnv = "YES" savedToolIdentifier = "" useCustomWorkingDirectory = "NO" debugDocumentVersioning = "YES">
      <BuildableProductRunnable runnableDebuggingMode = "0">
         {ref}
      </BuildableProductRunnable>
   </ProfileAction>
   <AnalyzeAction buildConfiguration = "Debug"></AnalyzeAction>
   <ArchiveAction buildConfiguration = "Release" revealArchiveInOrganizer = "YES"></ArchiveAction>
</Scheme>
"""
open(os.path.join(sdir, f"{NAME}.xcscheme"), "w").write(scheme)

ALL = ["UIInterfaceOrientationPortrait", "UIInterfaceOrientationPortraitUpsideDown",
       "UIInterfaceOrientationLandscapeLeft", "UIInterfaceOrientationLandscapeRight"]
plist = {
    "CFBundleDevelopmentRegion": "$(DEVELOPMENT_LANGUAGE)", "CFBundleDisplayName": "Pluck & Relax",
    "CFBundleExecutable": "$(EXECUTABLE_NAME)", "CFBundleIdentifier": "$(PRODUCT_BUNDLE_IDENTIFIER)",
    "CFBundleInfoDictionaryVersion": "6.0", "CFBundleName": "$(PRODUCT_NAME)",
    "CFBundlePackageType": "$(PRODUCT_BUNDLE_PACKAGE_TYPE)", "CFBundleShortVersionString": "$(MARKETING_VERSION)",
    "CFBundleVersion": "$(CURRENT_PROJECT_VERSION)", "CFBundleLocalizations": ["en", "vi"],
    "LSRequiresIPhoneOS": True, "ITSAppUsesNonExemptEncryption": False,
    "LSApplicationCategoryType": "public.app-category.simulation-games",
    "UILaunchScreen": {"UIColorName": "LaunchBackground"},
    "UIApplicationSceneManifest": {"UIApplicationSupportsMultipleScenes": False},
    "UISupportedInterfaceOrientations": ["UIInterfaceOrientationPortrait"],
    "UISupportedInterfaceOrientations~ipad": ALL,
}
with open(os.path.join(ROOT, "Game", "Info.plist"), "wb") as f:
    plistlib.dump(plist, f)
print("ok", NAME, BUNDLE_ID, VERSION, BUILD)
