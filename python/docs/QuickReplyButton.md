# QuickReplyButton


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] [default to 'QUICK_REPLY']
**text** | **str** |  | 

## Example

```python
from openping.models.quick_reply_button import QuickReplyButton

# TODO update the JSON string below
json = "{}"
# create an instance of QuickReplyButton from a JSON string
quick_reply_button_instance = QuickReplyButton.from_json(json)
# print the JSON string representation of the object
print(QuickReplyButton.to_json())

# convert the object into a dict
quick_reply_button_dict = quick_reply_button_instance.to_dict()
# create an instance of QuickReplyButton from a dict
quick_reply_button_from_dict = QuickReplyButton.from_dict(quick_reply_button_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


