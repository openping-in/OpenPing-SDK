
# SupportedApp

One Android build allowed to receive a one-tap / zero-tap code.

## Properties

Name | Type
------------ | -------------
`packageName` | string
`signatureHash` | string

## Example

```typescript
import type { SupportedApp } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "packageName": null,
  "signatureHash": null,
} satisfies SupportedApp

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as SupportedApp
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


