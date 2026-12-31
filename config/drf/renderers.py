from rest_framework.renderers import JSONRenderer


class EnvelopeJSONRenderer(JSONRenderer):
    def render(
        self,
        data,
        accepted_media_type=None,
        renderer_context=None,
    ):
        response = (renderer_context or {}).get("response")

        if response is not None:
            status_code = response.status_code

            if status_code == 204:
                return b""

            if 200 <= status_code < 300:
                view = (renderer_context or {}).get("view")
                paginator = getattr(view, "paginator", None)

                is_paginated = (
                    paginator is not None
                    and getattr(paginator, "page", None) is not None
                )

                if is_paginated:
                    data = {
                        "success": True,
                        **data,
                    }
                else:
                    data = {
                        "success": True,
                        "data": data,
                    }

        return super().render(
            data,
            accepted_media_type,
            renderer_context,
        )
