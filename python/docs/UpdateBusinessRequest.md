# UpdateBusinessRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**org_name** | **str** |  | 
**org_website** | **str** |  | [optional] [default to '']
**address_line_1** | **str** |  | [optional] [default to '']
**city** | **str** |  | [optional] [default to '']
**state** | **str** |  | [optional] [default to '']
**postal_code** | **str** |  | [optional] [default to '']
**country** | **str** |  | [optional] [default to '']
**timezone** | **str** |  | [optional] [default to '']

## Example

```python
from openping.models.update_business_request import UpdateBusinessRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateBusinessRequest from a JSON string
update_business_request_instance = UpdateBusinessRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateBusinessRequest.to_json())

# convert the object into a dict
update_business_request_dict = update_business_request_instance.to_dict()
# create an instance of UpdateBusinessRequest from a dict
update_business_request_from_dict = UpdateBusinessRequest.from_dict(update_business_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


