#pragma once

#include "portable_int128.hpp"

#include <algorithm>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

namespace boost::multiprecision {

class cpp_int {
public:
  cpp_int() = default;

  template <typename Integer,
            std::enable_if_t<std::is_integral_v<Integer>, int> = 0>
  cpp_int(Integer value)
  {
    assign_integer(value);
  }

  cpp_int(euler_i128 value)
  {
    if (value < 0)
    {
      sign_ = -1;
      assign_unsigned(static_cast<euler_u128>(-(value + 1)) + 1);
    }
    else
      assign_unsigned(static_cast<euler_u128>(value));
  }

  cpp_int(euler_u128 value)
  {
    assign_unsigned(value);
  }

  explicit cpp_int(const char* value)
  {
    read(value);
  }

  explicit cpp_int(const std::string& value)
  {
    read(value);
  }

  cpp_int& operator+=(const cpp_int& other)
  {
    if (sign_ == other.sign_)
      add_absolute(other);
    else if (absolute_compare(*this, other) >= 0)
      subtract_absolute(other);
    else
    {
      auto result = other;
      result.subtract_absolute(*this);
      *this = std::move(result);
    }
    trim();
    return *this;
  }

  cpp_int& operator-=(const cpp_int& other)
  {
    return *this += -other;
  }

  cpp_int& operator*=(const cpp_int& other)
  {
    if (is_zero() || other.is_zero())
    {
      digits_.clear();
      sign_ = 1;
      return *this;
    }

    std::vector<std::uint32_t> result(digits_.size() + other.digits_.size(), 0);
    for (std::size_t left = 0; left < digits_.size(); left++)
    {
      std::uint64_t carry = 0;
      for (std::size_t right = 0;
           right < other.digits_.size() || carry != 0; right++)
      {
        const auto product =
            static_cast<std::uint64_t>(result[left + right]) + carry
            + (right < other.digits_.size()
                   ? static_cast<std::uint64_t>(digits_[left])
                         * other.digits_[right]
                   : 0);
        result[left + right] = static_cast<std::uint32_t>(product % Base);
        carry = product / Base;
      }
    }
    digits_ = std::move(result);
    sign_ *= other.sign_;
    trim();
    return *this;
  }

  cpp_int& operator/=(const cpp_int& other)
  {
    *this = divmod(*this, other).first;
    return *this;
  }

  cpp_int& operator%=(const cpp_int& other)
  {
    *this = divmod(*this, other).second;
    return *this;
  }

  cpp_int& operator<<=(unsigned int bits)
  {
    while (bits-- > 0)
      multiply_small(2);
    return *this;
  }

  cpp_int operator-() const
  {
    auto result = *this;
    if (!result.is_zero())
      result.sign_ = -result.sign_;
    return result;
  }

  explicit operator bool() const
  {
    return !is_zero();
  }

  template <typename Target>
  Target convert_to() const
  {
    if constexpr (std::is_same_v<Target, std::string>)
      return to_string();
    else if constexpr (std::is_floating_point_v<Target>)
    {
      Target result = 0;
      for (std::size_t index = digits_.size(); index-- > 0;)
        result = result * static_cast<Target>(Base)
                 + static_cast<Target>(digits_[index]);
      return sign_ < 0 ? -result : result;
    }
    else
    {
      Target result = 0;
      for (std::size_t index = digits_.size(); index-- > 0;)
        result = result * static_cast<Target>(Base)
                 + static_cast<Target>(digits_[index]);
      return sign_ < 0 ? -result : result;
    }
  }

  template <typename Target>
  explicit operator Target() const
  {
    return convert_to<Target>();
  }

  std::string to_string() const
  {
    if (is_zero())
      return "0";
    std::ostringstream output;
    if (sign_ < 0)
      output << '-';
    output << digits_.back();
    for (std::size_t index = digits_.size() - 1; index-- > 0;)
      output << std::setw(BaseDigits) << std::setfill('0') << digits_[index];
    return output.str();
  }

  friend cpp_int operator+(cpp_int left, const cpp_int& right)
  {
    return left += right;
  }

  friend cpp_int operator-(cpp_int left, const cpp_int& right)
  {
    return left -= right;
  }

  friend cpp_int operator*(cpp_int left, const cpp_int& right)
  {
    return left *= right;
  }

  friend cpp_int operator/(cpp_int left, const cpp_int& right)
  {
    return left /= right;
  }

  friend cpp_int operator%(cpp_int left, const cpp_int& right)
  {
    return left %= right;
  }

  friend cpp_int operator<<(cpp_int value, unsigned int bits)
  {
    return value <<= bits;
  }

  friend bool operator==(const cpp_int& left, const cpp_int& right)
  {
    return left.sign_ == right.sign_ && left.digits_ == right.digits_;
  }

  friend bool operator<(const cpp_int& left, const cpp_int& right)
  {
    if (left.sign_ != right.sign_)
      return left.sign_ < right.sign_;
    const auto comparison = absolute_compare(left, right);
    return left.sign_ > 0 ? comparison < 0 : comparison > 0;
  }

  friend bool operator!=(const cpp_int& left, const cpp_int& right)
  {
    return !(left == right);
  }

  friend bool operator>(const cpp_int& left, const cpp_int& right)
  {
    return right < left;
  }

  friend bool operator<=(const cpp_int& left, const cpp_int& right)
  {
    return !(right < left);
  }

  friend bool operator>=(const cpp_int& left, const cpp_int& right)
  {
    return !(left < right);
  }

  friend std::ostream& operator<<(std::ostream& output, const cpp_int& value)
  {
    return output << value.to_string();
  }

private:
  static constexpr std::uint32_t Base = 1000000000;
  static constexpr int BaseDigits = 9;
  std::vector<std::uint32_t> digits_;
  int sign_ = 1;

  bool is_zero() const
  {
    return digits_.empty();
  }

  template <typename Integer>
  void assign_integer(Integer value)
  {
    if constexpr (std::is_signed_v<Integer>)
    {
      if (value < 0)
      {
        sign_ = -1;
        using Unsigned = std::make_unsigned_t<Integer>;
        assign_unsigned(static_cast<Unsigned>(-(value + 1)) + 1);
        return;
      }
    }
    assign_unsigned(value);
  }

  template <typename Unsigned>
  void assign_unsigned(Unsigned value)
  {
    digits_.clear();
    while (value != 0)
    {
      digits_.push_back(static_cast<std::uint32_t>(value % Base));
      value /= Base;
    }
  }

  void read(const std::string& value)
  {
    digits_.clear();
    sign_ = 1;
    std::size_t start = 0;
    if (!value.empty() && (value[0] == '-' || value[0] == '+'))
    {
      sign_ = value[0] == '-' ? -1 : 1;
      start = 1;
    }
    for (std::size_t end = value.size(); end > start;)
    {
      const auto begin =
          end >= start + BaseDigits ? end - BaseDigits : start;
      std::uint32_t block = 0;
      for (std::size_t index = begin; index < end; index++)
      {
        if (value[index] < '0' || value[index] > '9')
          throw std::invalid_argument("invalid integer");
        block = block * 10 + static_cast<std::uint32_t>(value[index] - '0');
      }
      digits_.push_back(block);
      end = begin;
    }
    trim();
  }

  void trim()
  {
    while (!digits_.empty() && digits_.back() == 0)
      digits_.pop_back();
    if (digits_.empty())
      sign_ = 1;
  }

  static int absolute_compare(const cpp_int& left, const cpp_int& right)
  {
    if (left.digits_.size() != right.digits_.size())
      return left.digits_.size() < right.digits_.size() ? -1 : 1;
    for (std::size_t index = left.digits_.size(); index-- > 0;)
      if (left.digits_[index] != right.digits_[index])
        return left.digits_[index] < right.digits_[index] ? -1 : 1;
    return 0;
  }

  void add_absolute(const cpp_int& other)
  {
    std::uint64_t carry = 0;
    for (std::size_t index = 0;
         index < std::max(digits_.size(), other.digits_.size()) || carry != 0;
         index++)
    {
      if (index == digits_.size())
        digits_.push_back(0);
      const auto sum = static_cast<std::uint64_t>(digits_[index]) + carry
                       + (index < other.digits_.size() ? other.digits_[index] : 0);
      digits_[index] = static_cast<std::uint32_t>(sum % Base);
      carry = sum / Base;
    }
  }

  void subtract_absolute(const cpp_int& other)
  {
    std::int64_t carry = 0;
    for (std::size_t index = 0; index < other.digits_.size() || carry != 0;
         index++)
    {
      auto difference = static_cast<std::int64_t>(digits_[index]) - carry
                        - (index < other.digits_.size()
                               ? other.digits_[index] : 0);
      carry = difference < 0 ? 1 : 0;
      if (difference < 0)
        difference += Base;
      digits_[index] = static_cast<std::uint32_t>(difference);
    }
    trim();
  }

  void multiply_small(std::uint32_t value)
  {
    if (value == 0 || is_zero())
    {
      digits_.clear();
      sign_ = 1;
      return;
    }
    std::uint64_t carry = 0;
    for (auto& digit : digits_)
    {
      const auto product = static_cast<std::uint64_t>(digit) * value + carry;
      digit = static_cast<std::uint32_t>(product % Base);
      carry = product / Base;
    }
    if (carry != 0)
      digits_.push_back(static_cast<std::uint32_t>(carry));
  }

  void divide_small(std::uint32_t value)
  {
    std::uint64_t remainder = 0;
    for (std::size_t index = digits_.size(); index-- > 0;)
    {
      const auto current = digits_[index] + remainder * Base;
      digits_[index] = static_cast<std::uint32_t>(current / value);
      remainder = current % value;
    }
    trim();
  }

  void shift_base()
  {
    if (digits_.empty())
      digits_.push_back(0);
    else
      digits_.insert(digits_.begin(), 0);
  }

  static cpp_int absolute(cpp_int value)
  {
    value.sign_ = 1;
    return value;
  }

  static std::pair<cpp_int, cpp_int> divmod(
      const cpp_int& dividend, const cpp_int& divisor)
  {
    if (divisor.is_zero())
      throw std::overflow_error("division by zero");

    const auto normalization =
        Base / (static_cast<std::uint64_t>(divisor.digits_.back()) + 1);
    auto left = absolute(dividend);
    auto right = absolute(divisor);
    left.multiply_small(static_cast<std::uint32_t>(normalization));
    right.multiply_small(static_cast<std::uint32_t>(normalization));

    cpp_int quotient;
    quotient.digits_.assign(left.digits_.size(), 0);
    cpp_int remainder;
    for (std::size_t index = left.digits_.size(); index-- > 0;)
    {
      remainder.shift_base();
      remainder.digits_[0] = left.digits_[index];
      remainder.trim();

      const auto rightSize = right.digits_.size();
      const auto high =
          remainder.digits_.size() <= rightSize ? 0 : remainder.digits_[rightSize];
      const auto next =
          remainder.digits_.size() < rightSize ? 0 : remainder.digits_[rightSize - 1];
      auto estimate =
          (static_cast<std::uint64_t>(high) * Base + next)
          / right.digits_.back();
      if (estimate >= Base)
        estimate = Base - 1;

      auto product = right;
      product.multiply_small(static_cast<std::uint32_t>(estimate));
      while (remainder < product)
      {
        estimate--;
        product -= right;
      }
      remainder -= product;
      quotient.digits_[index] = static_cast<std::uint32_t>(estimate);
    }

    quotient.sign_ = dividend.sign_ * divisor.sign_;
    remainder.sign_ = dividend.sign_;
    quotient.trim();
    remainder.divide_small(static_cast<std::uint32_t>(normalization));
    return {quotient, remainder};
  }
};

}  // namespace boost::multiprecision
