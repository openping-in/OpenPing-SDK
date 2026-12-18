
# SendBody


## Properties

Name | Type
------------ | -------------
`type` | string
`text` | string
`templateId` | string
`variables` | { [key: string]: any; }
`assetId` | string
`replyTo` | string
`emoji` | string
`resendOf` | string
`confirmDuplicateRisk` | boolean

## Example

```typescript
import type { SendBody } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "type": null,
  "text": null,
  "templateId": null,
  "variables": null,
  "assetId": null,
  "replyTo": null,
  "emoji": null,
  "resendOf": null,
  "confirmDuplicateRisk": null,
} satisfies SendBody

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as SendBody
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


