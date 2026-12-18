
# ContactCreate


## Properties

Name | Type
------------ | -------------
`name` | string
`phone` | [PhoneNumber](PhoneNumber.md)
`instagramUsername` | string
`facebookUserId` | string

## Example

```typescript
import type { ContactCreate } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "name": null,
  "phone": null,
  "instagramUsername": null,
  "facebookUserId": null,
} satisfies ContactCreate

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as ContactCreate
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


