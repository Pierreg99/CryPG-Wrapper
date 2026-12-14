require 'fiddle'
class Wrapper
  def initialize(path)
    raise ArgumentError, 'absolute trusted path required' unless File.absolute_path(path)==path
    @lib=Fiddle.dlopen(path)
    version=Fiddle::Function.new(@lib['crypg_abi_version'],[],Fiddle::TYPE_INT)
    raise 'ABI mismatch' unless version.call==1
    @add=Fiddle::Function.new(@lib['crypg_add_packed'],[Fiddle::TYPE_INT,Fiddle::TYPE_INT],Fiddle::TYPE_LONG_LONG)
  end
  def add(a,b)
    raise RangeError unless [a,b].all?{|v| v.is_a?(Integer)&&v.between?(-2147483648,2147483647)}
    r=@add.call(a,b)
    raise RangeError,'overflow' unless (r>>32)==0
    v=r&0xffffffff
    v>=0x80000000 ? v-0x100000000 : v
  end
end
