# Utils for converting AAMP to a YAML representation and vice versa.
import aamp
import io
import typing
import yaml
import aamp.yaml_util as yu

def aamp_to_yml(input_data: bytes) -> bytes:
    # Keep AAMP representers and reader state off PyYAML's shared classes.
    class Dumper(getattr(yaml, 'CDumper', yaml.Dumper)):
        pass

    yu.register_representers(Dumper)
    reader = aamp.Reader(input_data, track_strings=True)
    root = reader.parse()
    Dumper.__aamp_reader = reader
    return yaml.dump(root, Dumper=Dumper, allow_unicode=True, encoding='utf-8', default_flow_style=None)

def yml_to_aamp(input_data: bytes) -> bytes:
    class Loader(getattr(yaml, 'CSafeLoader', yaml.SafeLoader)):
        pass

    yu.register_constructors(Loader)
    root = yaml.load(input_data, Loader=Loader)
    buf = io.BytesIO()
    aamp.Writer(root).write(buf)
    buf.seek(0)
    return buf.getvalue()
