# EmbeddedSignupRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**waba_id** | **str** |  | 
**phone_number_id** | **str** |  | 
**code** | **str** |  | 
**pin** | **str** |  | 

## Example

```python
from openping.models.embedded_signup_request import EmbeddedSignupRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EmbeddedSignupRequest from a JSON string
embedded_signup_request_instance = EmbeddedSignupRequest.from_json(json)
# print the JSON string representation of the object
print(EmbeddedSignupRequest.to_json())

# convert the object into a dict
embedded_signup_request_dict = embedded_signup_request_instance.to_dict()
# create an instance of EmbeddedSignupRequest from a dict
embedded_signup_request_from_dict = EmbeddedSignupRequest.from_dict(embedded_signup_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


