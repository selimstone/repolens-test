import { missingFunction } from "./this-module-does-not-exist";

export function runMissingImportTest() {
    return missingFunction();
}
